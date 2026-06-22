import csv
import database


def export_attendance():
    records = database.get_attendance()

    with open(
        "attendance_report.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Roll Number", "Name", "Date", "Status"]
        )

        writer.writerows(records)

    print("Attendance report exported successfully")
