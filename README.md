# Student Information System

A console-based Student Information System in Python for managing student records. Features include:
- Add new students
- View student records
- Update student information
- Delete students
- JSON data storage

## Project Structure

```
student-info-system/
├── src/
│   ├── models/
│   ├── services/
│   ├── utils/
│   └── main.py
├── data/
│   └── students.json
├── config/
│   └── config.json
├── logs/
├── tests/
├── README.md
├── requirements.txt
└── .gitignore
```

## Getting Started

1. Install dependencies (if any). For basic use, only Python 3 is needed.

2. From the project root, run:

```
python src/main.py
```

This will start the command-line menu interface for managing student information.

## Data Storage
- Student data is stored in `data/students.json`. This file is generated automatically when you add students.

## Customization
- Edit or extend the model, services, or utilities in the respective folders for new features.
