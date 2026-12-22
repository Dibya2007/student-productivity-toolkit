# Student Productivity Toolkit

A small, beginner-friendly collection of command-line tools to help students plan study sessions, calculate academic scores, and keep track of daily tasks.

## Features

- **Study planner:** calculate focused study time and break time from a session plan.
- **Grade calculator:** calculate percentage and an optional weighted average.
- **Task tracker:** add, list, complete, and remove tasks stored locally in a JSON file.
- **No third-party dependencies:** built with the Python standard library.

## Requirements

- Python 3.10 or newer

## Quick start

Clone the repository:

```bash
git clone https://github.com/Dibya2007/student-productivity-toolkit.git
cd student-productivity-toolkit
```

Run the interactive menu:

```bash
python main.py
```

You can also use each tool directly:

```bash
python study_planner.py --sessions 3 --minutes 50 --break-minutes 10
python grade_calculator.py --marks 420 --total 500
python task_tracker.py add "Revise statistics"
python task_tracker.py list
python task_tracker.py done 1
```

Tasks are saved in `tasks.json` in the current working directory. The file is created automatically when you add your first task.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
student-productivity-toolkit/
├── main.py
├── study_planner.py
├── grade_calculator.py
├── task_tracker.py
├── README.md
├── CONTRIBUTING.md
├── LICENSE
└── tests/
    └── test_tools.py
```

## Contributing

Suggestions and improvements are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

This project is released under the MIT License. See [LICENSE](LICENSE).

---

This is a learning-focused community project. Please verify important academic calculations against your institution's official rules.
