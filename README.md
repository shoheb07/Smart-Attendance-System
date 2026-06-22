# Smart-Attendance-System
Smart Attendance System is a Python-based desktop application that helps manage student attendance efficiently. It allows users to add students, mark daily attendance, search records, and generate attendance reports. The system uses SQLite for data storage and provides a simple and user-friendly interface.

Smart Attendance System

Smart Attendance System is a desktop application built with Python and SQLite for managing student attendance records. It allows users to add students, mark attendance, search records, and generate attendance reports through a simple and easy-to-use interface.

Features

- Add new students
- Mark daily attendance
- View attendance records
- Search students by roll number or name
- Delete student records
- Generate attendance reports
- Export attendance data to CSV
- Attendance percentage calculation
- User-friendly interface
- SQLite database support

Tech Stack

- Python
- Tkinter
- SQLite
- CSV

Project Structure

Smart-Attendance-System/
│
├── main.py
├── database.py
├── attendance.db
├── csv_export.py
├── requirements.txt
└── README.md

Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/Smart-Attendance-System.git
```

2. Navigate to the project directory

```bash
cd Smart-Attendance-System
```

3. Run the application

```bash
python main.py
```

Database Schema

Students Table

- id
- roll_no
- name

Attendance Table

- id
- student_id
- date
- status

Dependencies

- sqlite3
- tkinter
- csv

Future Enhancements

- Face Recognition Attendance
- QR Code Attendance
- PDF Report Generation
- Email Notifications
- Multi-user Login System
- Cloud Database Support

Screenshots

Add screenshots of the application here.

Contributing

Contributions are welcome. Feel free to fork this repository and submit pull requests.

License

This project is licensed under the MIT License.

Author

Developed using Python for efficient student attendance management.
