"""Write the calendar one-liner to the entry file."""

from pathlib import Path

CALENDAR_LINE = (
    "I told my calendar I needed space, so it gave me 47 reminders, "
    "3 rescheduled meetings, and one free Sunday in 2027 that it has "
    "already booked, in pen, for catching up."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(CALENDAR_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
