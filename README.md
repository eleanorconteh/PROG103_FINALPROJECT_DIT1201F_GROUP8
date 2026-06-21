# Health Clinic Management System

A modern desktop application for managing clinic records, including patients, doctors, appointments, prescriptions, reports, and settings.

## Features

- Patient management
- Doctor management
- Appointment management
- Prescription management
- Reports page
- Settings page
- Search, add, update, delete, show all, and clear actions
- SQLite database storage
- Modern dark dashboard interface

## Requirements

This project uses:

- Python 3.10+
- customtkinter
- tkinter
- sqlite3 (built into Python)
- pillow

Install the Python packages with:

```bash
pip install -r requirements.txt
```

## How to Run

1. Extract the project folder.
2. Open the folder in VS Code, PyCharm, or another Python editor.
3. Run:

```bash
python main.py
```

If your project uses a different main file, run that file instead.

## Project Structure

```text
health_clinic_appointment_system/
├── main.py
├── database.py
├── theme.py
├── patients.py
├── doctors.py
├── appointments.py
├── prescriptions.py
├── reports.py
├── settings.py
├── utils.py
├── requirements.txt
└── clinic.db
```

## Database

The system uses SQLite to store records locally in `clinic.db`.  
The database tables are created automatically when the app starts.

## Notes

- Make sure all project files stay in the same folder.
- If the database is empty, start by adding a doctor and a patient before creating appointments.
- Use the search box and action buttons on each page to manage records properly.

## Author

Eleanor.Z.Conteh

Prepared for a Health Clinic Management System project.
