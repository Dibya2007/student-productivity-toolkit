"""Study-session time calculations and command-line interface."""

import argparse


def calculate_study_time(sessions: int, minutes_per_session: int,
                         break_minutes: int = 0) -> dict[str, int]:
    """Return focused, break, and total planned minutes.

    Breaks are counted only between sessions, not after the final session.
    """
    if sessions < 1:
        raise ValueError("sessions must be at least 1")
    if minutes_per_session < 1:
        raise ValueError("minutes_per_session must be at least 1")
    if break_minutes < 0:
        raise ValueError("break_minutes cannot be negative")

    study = sessions * minutes_per_session
    breaks = (sessions - 1) * break_minutes
    return {
        "study_minutes": study,
        "break_minutes": breaks,
        "total_minutes": study + breaks,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Plan focused study sessions.")
    parser.add_argument("--sessions", type=int, required=True)
    parser.add_argument("--minutes", type=int, required=True,
                        help="Focused minutes per session")
    parser.add_argument("--break-minutes", type=int, default=0,
                        help="Break minutes between sessions")
    args = parser.parse_args()

    try:
        result = calculate_study_time(
            args.sessions, args.minutes, args.break_minutes
        )
    except ValueError as error:
        parser.error(str(error))

    print(f"Focused study: {result['study_minutes']} minutes")
    print(f"Breaks: {result['break_minutes']} minutes")
    print(f"Total planned time: {result['total_minutes']} minutes")


if __name__ == "__main__":
    main()
