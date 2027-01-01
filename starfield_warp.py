"""
Warp-speed starfield in the terminal.

Stars live in 3D space (x, y, z) and fly towards you. Each frame
projects them onto the 2D screen with perspective division, so the
closer a star gets, the faster and brighter it moves - the classic
flying-through-space effect, in about 80 lines of pure Python.

    python3 starfield_warp.py

Press Ctrl+C to drop out of warp.
"""

import random
import time

WIDTH = 76
HEIGHT = 26
STAR_COUNT = 140
SPEED = 0.55


class Star:
    def __init__(self):
        self.reset(far=random.random() < 0.9)

    def reset(self, far=True):
        self.x = random.uniform(-1, 1)
        self.y = random.uniform(-1, 1)
        # far stars start deep in space, near ones closer to the ship
        self.z = random.uniform(0.6, 1.0) if far else random.uniform(0.05, 0.6)

    def step(self):
        self.z -= SPEED * 0.02
        if self.z <= 0.02:
            self.reset()

    def project(self):
        """Perspective projection: divide by depth."""
        scale = 0.6 / self.z
        screen_x = int(WIDTH / 2 + self.x * scale * WIDTH / 2)
        screen_y = int(HEIGHT / 2 + self.y * scale * HEIGHT / 2)
        return screen_x, screen_y

    @property
    def char(self):
        # closer = brighter and bigger
        if self.z < 0.18:
            return "@"
        if self.z < 0.35:
            return "*"
        if self.z < 0.6:
            return "+"
        return "."


def render(stars):
    grid = [[" "] * WIDTH for _ in range(HEIGHT)]
    for star in stars:
        x, y = star.project()
        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            # keep the brightest star when two overlap
            if grid[y][x] == " " or star.z < 0.35:
                grid[y][x] = star.char
            # motion streak: faint trail behind fast, close stars
            if star.z < 0.25:
                trail_x = int(WIDTH / 2 + (x - WIDTH / 2) * 0.92)
                trail_y = int(HEIGHT / 2 + (y - HEIGHT / 2) * 0.92)
                if 0 <= trail_x < WIDTH and 0 <= trail_y < HEIGHT:
                    if grid[trail_y][trail_x] == " ":
                        grid[trail_y][trail_x] = "'"
    return "\n".join("".join(row) for row in grid)


def main():
    stars = [Star() for _ in range(STAR_COUNT)]
    try:
        while True:
            for star in stars:
                star.step()
            print("\033[H\033[J" + render(stars))
            time.sleep(0.045)
    except KeyboardInterrupt:
        print("\nDropped out of warp.")


if __name__ == "__main__":
    main()
