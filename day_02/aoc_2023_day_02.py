# Advent of Code 2023
# Day 02
# Robin Bakker

import argparse
import logging
import sys

from pathlib import Path

PARENT_FOLDER = Path(__file__).parent
BASE_FILE_NAME = Path(__file__).stem
INPUT_FILE_NAME = f"{BASE_FILE_NAME}_input.txt"
SAMPLE_FILE_NAME = f"{BASE_FILE_NAME}_sample.txt"

INPUT_PATH = PARENT_FOLDER / INPUT_FILE_NAME
SAMPLE_PATH = PARENT_FOLDER / SAMPLE_FILE_NAME


logger = logging.getLogger("aoc_logger")
log_handler = logging.StreamHandler()
log_handler.setLevel("DEBUG")
logger.addHandler(log_handler)


# ---=== PROBLEM CODE BELOW ===---


def parse_input(data_path: Path) -> dict[int, list[list[dict[str, int]]]]:
    """
    Reads and formats input.
    Should return the input data in a format where it is ready to be worked on.
    """
    with open(data_path, "r") as raw_input:
        lines = [l.strip() for l in raw_input.readlines()]
        games: dict[int, list[list[dict[str, int]]]] = {}
        for line in lines:
            game, rounds = line.split(": ")
            games[int(game.split()[1])] = [
                [   
                    {
                        hand.split()[1]: int(hand.split()[0])
                    }
                    for hand in round.split(', ')
                ]
                for round in rounds.split('; ')
            ]
        return games


def part_1(games: dict[int, list[list[dict[str, int]]]]):
    """Solution code for Part 1. Should return the solution."""
    out = 0
    for game, hands in games.items():
        possible = True
        for hand in hands:
            for throw in hand:
                if throw.get('red', 0) > 12: possible = False
                if throw.get('green', 0) > 13: possible = False
                if throw.get('blue', 0) > 14: possible = False
        if possible: out += game
    return out


def part_2(games: dict[int, list[list[dict[str, int]]]]):
    """Solution code for Part 2. Should return the solution."""
    out = 0
    for game, hands in games.items():
        (r, g, b) = (0,0,0)
        for hand in hands:
            for throw in hand:
                if throw.get('red', 0) > r: r = throw.get('red', 0)
                if throw.get('green', 0) > g: g = throw.get('green', 0)
                if throw.get('blue', 0) > b: b = throw.get('blue', 0)
        out += r * g * b
    return out


def run_direct():
    """
    This function runs if this file is executed directly, rather than using the
    justfile interface. Useful for quick debugging and checking your work.
    """
    print(parse_input(SAMPLE_PATH))


# ---=== PROBLEM CODE ABOVE ===---


def problem_dispatch(mode: str, part: int, log_level: str = None):
    if log_level is not None:
        logger.setLevel(log_level.upper())
    parts = {1: part_1, 2: part_2}
    inputs = {"check": parse_input(SAMPLE_PATH), "solve": parse_input(INPUT_PATH)}
    return parts[part](inputs[mode])


def run_cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", type=str, choices={"check", "solve"})
    parser.add_argument("part", type=int, choices={1, 2})
    parser.add_argument(
        "--log-level",
        type=str,
        required=False,
        choices={"CRITICAL", "ERROR", "WARNING", "INFO", "DEBUG"},
    )
    args = parser.parse_args()
    print(problem_dispatch(args.mode, args.part, args.log_level))


if __name__ == "__main__":
    if len(sys.argv) == 1:
        raise SystemExit(run_direct())
    else:
        raise SystemExit(run_cli())
