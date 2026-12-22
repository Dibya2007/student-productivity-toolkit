"""Interactive menu for the Student Productivity Toolkit."""

from grade_calculator import calculate_percentage
from study_planner import calculate_study_time
from task_tracker import add_task, list_tasks, mark_done


def ask_int(prompt: str, minimum: int = 0) -> int:
    """Read an integer from the user with basic validation."""
    while True:
        try:
            value = int(input(prompt))
            if value < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a whole number.")


def main() -> None:
    """Run the toolkit menu."""
    while True:
        print("\n=== Student Productivity Toolkit ===")
        print("1. Plan a study session")
        print("2. Calculate percentage")
        print("3. Add a task")
        print("4. List tasks")
        print("5. Mark a task complete")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            sessions = ask_int("Number of study sessions: ", 1)
            minutes = ask_int("Minutes per session: ", 1)
            breaks = ask_int("Break minutes between sessions: ", 0)
            result = calculate_study_time(sessions, minutes, breaks)
            print(f"Focused study time: {result['study_minutes']} minutes")
            print(f"Break time: {result['break_minutes']} minutes")
            print(f"Total planned time: {result['total_minutes']} minutes")
        elif choice == "2":
            marks = ask_int("Marks obtained: ", 0)
            total = ask_int("Maximum marks: ", 1)
            try:
                print(f"Percentage: {calculate_percentage(marks, total):.2f}%")
            except ValueError as error:
                print(f"Error: {error}")
        elif choice == "3":
            description = input("Task description: ").strip()
            if description:
                task = add_task(description)
                print(f"Added task #{task['id']}: {task['description']}")
            else:
                print("Task description cannot be empty.")
        elif choice == "4":
            tasks = list_tasks()
            if not tasks:
                print("No tasks yet. Add one to get started.")
            for task in tasks:
                status = "Done" if task["done"] else "Pending"
                print(f"{task['id']}. [{status}] {task['description']}")
        elif choice == "5":
            task_id = ask_int("Task ID to complete: ", 1)
            if mark_done(task_id):
                print(f"Task #{task_id} marked complete.")
            else:
                print(f"Task #{task_id} was not found.")
        elif choice == "0":
            print("Good luck with your studies!")
            break
        else:
            print("Please choose one of the listed options.")


if __name__ == "__main__":
    main()
