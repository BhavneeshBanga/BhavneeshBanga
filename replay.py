"""Reproduce the Tuesday puzzle with Python 3. No network or packages needed.

This 52-week sample comes from the opening frame of my published SVG.
https://github.com/BhavneeshBanga/game-of-life-contribution-grid/blob/acf0b0c40bc534c0d5daad1dcf86b99d2bdfe7fa/life-grid-dark.svg
Each row runs from week 1 to 52. The rows are Sunday through Saturday.
Digits are contribution levels. A nonzero level means a live cell.
The wraparound rule matches step_life in my life_grid.py.
"""

LEVELS = (
    "0000000000001011121002003100211211111400004240101001",
    "0000000000000102000000000000104222112101200001000002",
    "0000001000000102110001000000023422412202000400100000",
    "0000000000021021010000000000030201011014000100000000",
    "0040000002002000000020000200001142001102000000000000",
    "0020003000010001001000000000124212111103001100103000",
    "0100020000000003210000000000124212202023011330010000",
)
HEIGHT, WIDTH = len(LEVELS), len(LEVELS[0])
assert (HEIGHT, WIDTH) == (7, 52) and all(len(row) == WIDTH for row in LEVELS)
SEED = frozenset((r, c) for r, row in enumerate(LEVELS)
                 for c, level in enumerate(row) if level != "0")


def step(board):
    """A cell is born with three neighbors, or survives with two or three."""
    counts = {}
    for row, col in board:
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr or dc:
                    neighbor = ((row + dr) % HEIGHT, (col + dc) % WIDTH)
                    counts[neighbor] = counts.get(neighbor, 0) + 1
    return frozenset(cell for cell, n in counts.items()
                     if n == 3 or (n == 2 and cell in board))


def observe(board, limit=5000):
    """Return the first generation of the cycle, its length and all unique boards."""
    seen = {}
    frames = []
    while board not in seen:
        if len(frames) >= limit:
            raise RuntimeError("No repeat found within the generation limit.")
        seen[board] = len(frames)
        frames.append(board)
        board = step(board)
    return seen[board], len(frames) - seen[board], frames


def render(board):
    return "\n".join("".join("#" if (r, c) in board else "." for c in range(WIDTH))
                     for r in range(HEIGHT))


if __name__ == "__main__":
    assert len(SEED) == 123
    original = observe(SEED)
    assert original[:2] == (193, 1) and not original[2][-1]
    print("Original graph   123 live cells at generation 0, empty at 193.")
    for choice, week in zip("ABC", (48, 49, 50)):
        tuesday = (2, week - 1)
        assert tuesday not in SEED
        start, period, frames = observe(SEED | {tuesday})
        final = frames[start]
        print(f"\n{choice} / Tuesday in week {week}")
        print(f"Cycle starts at {start}, period {period}, live cells {len(final)}.")
        print(render(final))
        if choice == "A":
            assert start == 44 and period == 1
            assert final == {(0, 41), (0, 42), (1, 41), (1, 42)}
        if choice == "B":
            assert start == 42 and period == 1456 and len(final) == 5
            # Each four generations the glider steps one row down and one column left.
            shifted = {((r + 1) % HEIGHT, (c - 1) % WIDTH) for r, c in final}
            assert shifted == frames[start + 4]
            assert step(frames[-1]) == final
            visited = set().union(*frames[start:])
            assert len(visited) == WIDTH * HEIGHT
            print("The glider visits every square and returns to its exact state at 1498.")
        if choice == "C":
            assert frames[2] == original[2][2]
            assert start == 193 and not final
            print("This seed rejoins the original timeline at generation 2.")
