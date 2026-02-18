#!/usr/bin/env python3

import sys

import colorama
from ortools.init.python import init
from ortools.linear_solver import pywraplp


COLORS = {
    "a": colorama.Back.RED,
    "b": colorama.Back.GREEN,
    "c": colorama.Back.YELLOW,
    "d": colorama.Back.BLUE,
    "e": colorama.Back.MAGENTA,
    "f": colorama.Back.CYAN,
    "g": colorama.Back.WHITE,
}

LETTERS = list(COLORS)


def i3_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 0),
            (r + 1, c + 0),
            (r + 2, c + 0),
        ],
        "090": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 0, c + 2),
        ],
    }


def v3_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 0),
            (r + 1, c + 0),
            (r + 1, c + 1),
        ],
        "090": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 1, c + 0),
        ],
        "180": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 1, c + 1),
        ],
        "270": lambda r, c: [
            (r + 0, c + 1),
            (r + 1, c + 0),
            (r + 1, c + 1),
        ],
    }


def i4_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 0),
            (r + 1, c + 0),
            (r + 2, c + 0),
            (r + 3, c + 0),
        ],
        "090": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 0, c + 2),
            (r + 0, c + 3),
        ],
    }


def l4_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 0),
            (r + 1, c + 0),
            (r + 2, c + 0),
            (r + 2, c + 1),
        ],
        "090": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 0, c + 2),
            (r + 1, c + 0),
        ],
        "180": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 1, c + 1),
            (r + 2, c + 1),
        ],
        "270": lambda r, c: [
            (r + 0, c + 2),
            (r + 1, c + 0),
            (r + 1, c + 1),
            (r + 1, c + 2),
        ],
    }


def l4p_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 1),
            (r + 1, c + 1),
            (r + 2, c + 0),
            (r + 2, c + 1),
        ],
        "090": lambda r, c: [
            (r + 0, c + 0),
            (r + 1, c + 0),
            (r + 1, c + 1),
            (r + 1, c + 2),
        ],
        "180": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 1, c + 0),
            (r + 2, c + 0),
        ],
        "270": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 0, c + 2),
            (r + 1, c + 2),
        ],
    }


def n4_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 1),
            (r + 1, c + 0),
            (r + 1, c + 1),
            (r + 2, c + 0),
        ],
        "090": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 1, c + 1),
            (r + 1, c + 2),
        ],
    }


def n4p_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 0),
            (r + 1, c + 0),
            (r + 1, c + 1),
            (r + 2, c + 1),
        ],
        "090": lambda r, c: [
            (r + 0, c + 1),
            (r + 0, c + 2),
            (r + 1, c + 0),
            (r + 1, c + 1),
        ],
    }


def o4_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 1, c + 0),
            (r + 1, c + 1),
        ],
    }


def t4_polyomino():
    return {
        "000": lambda r, c: [
            (r + 0, c + 0),
            (r + 1, c + 0),
            (r + 1, c + 1),
            (r + 2, c + 0),
        ],
        "090": lambda r, c: [
            (r + 0, c + 0),
            (r + 0, c + 1),
            (r + 0, c + 2),
            (r + 1, c + 1),
        ],
        "180": lambda r, c: [
            (r + 0, c + 1),
            (r + 1, c + 0),
            (r + 1, c + 1),
            (r + 2, c + 1),
        ],
        "270": lambda r, c: [
            (r + 0, c + 1),
            (r + 1, c + 0),
            (r + 1, c + 1),
            (r + 1, c + 2),
        ],
    }


POLYOMINOS = {
    "I3": i3_polyomino,
    "V3": v3_polyomino,
    "I4": i4_polyomino,
    "L4": l4_polyomino,
    "L4'": l4p_polyomino,
    "N4": n4_polyomino,
    "N4'": n4p_polyomino,
    "O4": o4_polyomino,
    "T4": t4_polyomino,
}


def read_shape():
    shape = []
    for line in (x.strip() for x in sys.stdin if x.strip()):
        row = []
        for ch in line:
            row.append(0 if ch == "." else 1)
        shape.append(row)
    return shape


def make_totals(shape):
    totals = []
    for r in range(len(shape)):
        row = []
        for c in range(len(shape[r])):
            row.append(0)
        totals.append(row)
    return totals


def make_indicators(solver, shape, totals, polyomino):
    indicators = {}
    for rotation, positions in polyomino().items():
        indicators[rotation] = []
        for r in range(len(shape)):
            row = []
            for c in range(len(shape[r])):
                row.append(solver.BoolVar(f"indicator_r{r}c{c}_{rotation}"))
            indicators[rotation].append(row)

        # Compute the sum for each spot.
        for r in range(len(shape)):
            for c in range(len(shape[r])):
                for rr, cc in positions(r, c):
                    if rr >= len(totals) or cc >= len(totals[rr]):
                        solver.Add(indicators[rotation][r][c] == 0)
                        continue
                    totals[rr][cc] += indicators[rotation][r][c]
    return indicators


def make_solution(shape, polyomino, indicators):
    i = 0
    solution = []
    for r in range(len(shape)):
        row = []
        for c in range(len(shape[r])):
            row.append(".")
        solution.append(row)
    for rotation, positions in polyomino().items():
        for r in range(len(shape)):
            for c in range(len(shape[r])):
                if indicators[rotation][r][c].solution_value() == 1:
                    for rr, cc in positions(r, c):
                        solution[rr][cc] = LETTERS[i]
                    i += 1
    return solution


def is_divisible(shape, polyomino):
    solver = pywraplp.Solver.CreateSolver("SCIP")

    # Create totals for each spot.
    totals = make_totals(shape)

    # Create indicator variables for placing a polyomino in each spot.
    indicators = make_indicators(solver, shape, totals, polyomino)

    # Ensure that the total is 1 if the shape covers a spot.
    # In other words, if the shape covers a spot, there must be a single
    # polyomino that covers that spot.
    for r in range(len(shape)):
        for c in range(len(shape[r])):
            solver.Add(shape[r][c] == totals[r][c])

    # Prefer solutions that use the minimum number of polyominos.
    solver.Minimize(sum(sum(sum(row) for row in rows) for rows in indicators.values()))

    status = solver.Solve()
    if status == pywraplp.Solver.OPTIMAL:
        return make_solution(shape, polyomino, indicators)


def with_color(ch):
    return COLORS.get(ch, "") + ch + colorama.Style.RESET_ALL


def main(args):
    colorama.init()
    shape = read_shape()
    for name, polyomino in POLYOMINOS.items():
        solution = is_divisible(shape, polyomino)
        if solution:
            print(name)
            for r in range(len(shape)):
                for c in range(len(shape[r])):
                    print(with_color(solution[r][c]), end="")
                print()
            print()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
