# Student Record Management System

A beginner-friendly command-line application written in Python that manages student records. It supports full **CRUD** operations (Create, Read, Update, Delete) and stores all data permanently in a **JSON** file.

## Features

- **Add** a new student (ID, name, age, marks)
- **View** all students
- **Search** a student by ID
- **Update** a student's name, age or marks
- **Delete** a student (with confirmation)
- **Persistent storage**: data is saved in `students.json` and loaded automatically on startup
- **Input validation**: rejects duplicate IDs, non-numeric input, empty names, and out-of-range age or marks
- **Error handling**: handles missing, empty or corrupted data files without crashing

## Technologies and Concepts Used

- Python 3
- Functions, parameters and return values
- Lists and dictionaries
- File handling and the `json` module
- Exception handling (`try` / `except`)
- Loops and conditional statements
- Modular code (functions in one file, menu in another)

## Project Structure

```
student-record-management/
├── student_manager.py   # CRUD functions, validation, load/save logic
├── main.py              # Menu loop (program entry point)
├── README.md
└── .gitignore
```

`students.json` is created automatically the first time you add a student.

## Requirements

- Python 3.8 or newer (Python 3.12+ if you use nested quotes inside f-strings)
- No external libraries needed (uses only the standard library)

## How to Run

1. Clone the repository:
   ```
   git clone https://github.com/mistrypareet26-dev/student-record-management.git
   cd student-record-management
   ```
2. Run the program:
   ```
   python main.py
   ```
   On macOS or Linux you may need `python3 main.py`.

## Usage

When the program starts, it shows a menu:

```
1. Add  2. View  3. Search  4. Update  5. Delete  6. Exit
Enter choice:
```

Enter the number of the action you want. The menu repeats after each action until you choose **6** to exit.

### Example session

```
Enter choice: 1
Enter your student id:101
Enter your name:Alex
Enter your age:20
Enter your marks:88
Student added successfully!

Enter choice: 2
id : 101, name : Alex, age : 20, marks : 88.0
```

## Data Format

Records are stored as a list of dictionaries in `students.json`:

```json
[
    {
        "id": 101,
        "name": "Alex",
        "age": 20,
        "marks": 88.0
    }
]
```

## Validation Rules

| Field | Rule |
|---|---|
| ID | Whole number, greater than 0, must be unique |
| Name | Cannot be empty |
| Age | Whole number between 0 and 100 |
| Marks | Number between 0 and 100 |

## Possible Improvements

- Sort students by marks and show the topper
- Show the class average
- Filter students above a given mark
- Export and import data as CSV
- Auto-generate student IDs
- Add automated tests with `unittest`

## What I Learned

- Structuring a program into small, reusable functions
- Reading and writing JSON files
- Validating user input and handling errors gracefully
- Debugging common issues such as `NameError`, `UnboundLocalError` and `JSONDecodeError`
- Using Git and GitHub to version and share a project

## Author

**Pareet Mistry**
GitHub: mistrypareet26-dev
