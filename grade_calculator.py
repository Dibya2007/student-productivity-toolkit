"""Academic percentage and weighted-average helpers."""

import argparse


def calculate_percentage(marks: float, total: float) -> float:
    """Calculate percentage after validating the score range."""
    if total <= 0:
        raise ValueError("total must be greater than zero")
    if marks < 0:
        raise ValueError("marks cannot be negative")
    if marks > total:
        raise ValueError("marks cannot be greater than total")
    return (marks / total) * 100


def calculate_weighted_average(scores: list[float],
                               weights: list[float]) -> float:
    """Calculate a weighted average; weights may be percentages or fractions."""
    if not scores or len(scores) != len(weights):
        raise ValueError("scores and weights must be non-empty and equal in length")
    if any(weight < 0 for weight in weights):
        raise ValueError("weights cannot be negative")
    if any(score < 0 or score > 100 for score in scores):
        raise ValueError("scores must be between 0 and 100")

    weight_sum = sum(weights)
    if weight_sum <= 0:
        raise ValueError("sum of weights must be greater than zero")
    return sum(score * weight for score, weight in zip(scores, weights)) / weight_sum


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate an academic percentage.")
    parser.add_argument("--marks", type=float, required=True)
    parser.add_argument("--total", type=float, required=True)
    args = parser.parse_args()

    try:
        percentage = calculate_percentage(args.marks, args.total)
    except ValueError as error:
        parser.error(str(error))

    print(f"Percentage: {percentage:.2f}%")


if __name__ == "__main__":
    main()
