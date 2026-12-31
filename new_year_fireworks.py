"""
New Year fireworks in the terminal.

A tiny particle simulation: rockets launch from the ground, burst at
their peak, and sparks fall under gravity while fading out. Run it
and watch the sky. Press Ctrl+C to stop.

    python3 new_year_fireworks.py

Happy New Year 2027.
"""

import math
import random
import time

WIDTH = 72
HEIGHT = 24
GRAVITY = 0.045
SPARK_CHARS = ["*", "+", ".", "'"]


class Particle:
    def __init__(self, x, y, vx, vy, life, char):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.life = life
        self.char = char

    def step(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += GRAVITY
        self.vx *= 0.985
        self.life -= 1


class Rocket:
    """Rises until it slows down, then bursts into sparks."""

    def __init__(self):
        self.x = random.uniform(8, WIDTH - 8)
        self.y = HEIGHT - 1
        self.vy = random.uniform(-1.15, -0.85)
        self.vx = random.uniform(-0.08, 0.08)

    def step(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += GRAVITY * 0.7

    @property
    def ready_to_burst(self):
        return self.vy >= -0.12

    def burst(self):
        sparks = []
        count = random.randint(36, 60)
        ring = random.random() < 0.4
        for i in range(count):
            angle = (2 * math.pi * i / count) if ring else random.uniform(0, 2 * math.pi)
            speed = random.uniform(0.55, 0.75) if ring else random.uniform(0.15, 0.8)
            sparks.append(Particle(
                self.x, self.y,
                math.cos(angle) * speed,
                math.sin(angle) * speed * 0.55,
                random.randint(14, 30),
                random.choice(SPARK_CHARS),
            ))
        return sparks


def render(rockets, sparks, frame):
    grid = [[" "] * WIDTH for _ in range(HEIGHT)]

    # a few stars that twinkle
    rng = random.Random(2027)
    for _ in range(40):
        sx, sy = rng.randrange(WIDTH), rng.randrange(HEIGHT - 6)
        if (frame + sx) % 7:
            grid[sy][sx] = "."

    for rocket in rockets:
        x, y = int(rocket.x), int(rocket.y)
        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            grid[y][x] = "|"
            if y + 1 < HEIGHT:
                grid[y + 1][x] = ":"

    for spark in sparks:
        x, y = int(spark.x), int(spark.y)
        if 0 <= x < WIDTH and 0 <= y < HEIGHT:
            # fade: fresh sparks are bright, old ones are faint
            grid[y][x] = spark.char if spark.life > 8 else "'"

    banner = "H A P P Y   N E W   Y E A R   2 0 2 7"
    start = (WIDTH - len(banner)) // 2
    for i, ch in enumerate(banner):
        if ch != " ":
            grid[HEIGHT - 2][start + i] = ch

    return "\n".join("".join(row) for row in grid)


def main():
    rockets, sparks = [], []
    frame = 0
    try:
        while True:
            if random.random() < 0.16 or not rockets:
                rockets.append(Rocket())

            still_rising = []
            for rocket in rockets:
                rocket.step()
                if rocket.ready_to_burst:
                    sparks.extend(rocket.burst())
                else:
                    still_rising.append(rocket)
            rockets = still_rising

            for spark in sparks:
                spark.step()
            sparks = [s for s in sparks if s.life > 0 and s.y < HEIGHT]

            print("\033[H\033[J" + render(rockets, sparks, frame))
            frame += 1
            time.sleep(0.07)
    except KeyboardInterrupt:
        print("\n2027. Let's build.")


if __name__ == "__main__":
    main()
