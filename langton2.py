#!/usr/bin/env python3
"""Langton's Ant — emergent behavior from simple rules on a 2D grid."""
import sys, os, time
def simulate(size=60, steps=11000):
    grid = [[0]*(size) for _ in range(size)]
    x, y, d = size//2, size//2, 0  # direction: 0=up,1=right,2=down,3=left
    dx, dy = [0,1,0,-1], [-1,0,1,0]
    for step in range(steps):
        if grid[y][x] == 0:
            d = (d + 1) % 4  # turn right
        else:
            d = (d - 1) % 4  # turn left
        grid[y][x] ^= 1
        x = (x + dx[d]) % size; y = (y + dy[d]) % size
        if step > steps - 20 or step % 500 == 0:
            os.system("clear" if os.name != "nt" else "cls")
            print(f"Step {step+1}/{steps}")
            for row in grid:
                print("".join("█" if c else "·" for c in row))
            time.sleep(0.05 if step > steps - 20 else 0.01)
if __name__ == "__main__":
    simulate(steps=int(sys.argv[1]) if len(sys.argv) > 1 else 11000)
