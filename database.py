import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().with_name("clinic.db")


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def _table_columns(table_name):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(f"PRAGMA table_info({table_name})")
    cols = [row[1] for row in cur.fetchall()]
    conn.close()
    return cols


def _add_column_if_missing(table_name, column_name, column_sql):
    if column_name in _table_columns(table_name):
        return

    conn = connect_db()
    cur = conn.cursor()
    cur.execute(f"ALTER TABLE {table_name} ADD COLUMN {column_sql}")
    conn.commit()
    conn.close()


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        patient_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        gender TEXT NOT NULL DEFAULT 'Other',
        phone TEXT NOT NULL,
        address TEXT NOT NULL DEFAULT ''
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS doctors(
        doctor_id INTEGER PRIMARY KEY,
        doctor_name TEXT NOT NULL,
        specialization TEXT NOT NULL,
        phone TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS appointments(
        appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER NOT NULL,
        doctor_id INTEGER NOT NULL,
        appointment_date TEXT NOT NULL,
        appointment_time TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'Pending',
        FOREIGN KEY(patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
        FOREIGN KEY(doctor_id) REFERENCES doctors(doctor_id) ON DELETE CASCADE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS prescriptions(
        prescription_id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER NOT NULL,
        doctor_id INTEGER NOT NULL,
        medicine TEXT NOT NULL,
        dosage TEXT NOT NULL,
        prescription_date TEXT NOT NULL,
        FOREIGN KEY(patient_id) REFERENCES patients(patient_id) ON DELETE CASCADE,
        FOREIGN KEY(doctor_id) REFERENCES doctors(doctor_id) ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()

    # Basic migration support for older databases
    _add_column_if_missing("patients", "gender", "gender TEXT NOT NULL DEFAULT 'Other'")
    _add_column_if_missing("patients", "address", "address TEXT NOT NULL DEFAULT ''")
    _add_column_if_missing("appointments", "status", "status TEXT NOT NULL DEFAULT 'Pending'")


def add_patient(patient_id, name, age, *extra):
    """
    Supports both:
    - add_patient(id, name, age, phone)
    - add_patient(id, name, age, gender, phone, address)
    """
    if len(extra) == 1:
        gender = "Other"
        phone = extra[0]
        address = ""
    elif len(extra) == 3:
        gender, phone, address = extra
    else:
        raise TypeError("add_patient expects 4 or 6 arguments.")

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO patients(patient_id, name, age, gender, phone, address)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (patient_id, name, age, gender, phone, address),
    )
    conn.commit()
    conn.close()


def get_patients():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT patient_id, name, age, gender, phone, address FROM patients ORDER BY patient_id")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_patient_by_id(patient_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT patient_id, name, age, gender, phone, address FROM patients WHERE patient_id = ?",
        (patient_id,),
    )
    row = cursor.fetchone()
    conn.close()
    return row


def delete_patient(patient_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE patient_id = ?", (patient_id,))
    conn.commit()
    conn.close()


def update_patient(patient_id, name, age, *extra):
    """
    Supports both:
    - update_patient(id, name, age, phone)
    - update_patient(id, name, age, gender, phone, address)
    """
    if len(extra) == 1:
        gender = "Other"
        phone = extra[0]
        address = ""
    elif len(extra) == 3:
        gender, phone, address = extra
    else:
        raise TypeError("update_patient expects 4 or 6 arguments.")

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        UPDATE patients
        SET name = ?, age = ?, gender = ?, phone = ?, address = ?
        WHERE patient_id = ?
        """,
        (name, age, gender, phone, address, patient_id),
    )
    conn.commit()
    conn.close()


def search_patient(search_text):
    """
    Returns a single patient record if found.
    Works with a numeric patient ID or a name search string.
    """
    conn = connect_db()
    cursor = conn.cursor()

    text = str(search_text).strip()
    if text.isdigit():
        cursor.execute(
            "SELECT patient_id, name, age, gender, phone, address FROM patients WHERE patient_id = ?",
            (int(text),),
        )
    else:
        cursor.execute(
            """
            SELECT patient_id, name, age, gender, phone, address
            FROM patients
            WHERE LOWER(name) LIKE LOWER(?)
            ORDER BY patient_id
            LIMIT 1
            """,
            (f"%{text}%",),
        )

    row = cursor.fetchone()
    conn.close()
    return row


def add_doctor(doctor_id, doctor_name, specialization, phone):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO doctors(doctor_id, doctor_name, specialization, phone)
        VALUES (?, ?, ?, ?)
        """,
        (doctor_id, doctor_name, specialization, phone),
    )
    conn.commit()
    conn.close()


def get_doctors():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT doctor_id, doctor_name, specialization, phone FROM doctors ORDER BY doctor_id")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_doctor_by_id(doctor_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT doctor_id, doctor_name, specialization, phone FROM doctors WHERE doctor_id = ?",
        (doctor_id,),
    )
    row = cursor.fetchone()
    conn.close()
    return row


def add_prescription(patient_id, doctor_id, medicine, dosage, prescription_date):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO prescriptions(patient_id, doctor_id, medicine, dosage, prescription_date)
        VALUES (?, ?, ?, ?, ?)
        """,
        (patient_id, doctor_id, medicine, dosage, prescription_date),
    )
    conn.commit()
    conn.close()


def get_prescriptions():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT
            pr.prescription_id,
            p.name AS patient_name,
            d.doctor_name,
            pr.medicine,
            pr.dosage,
            pr.prescription_date
        FROM prescriptions pr
        JOIN patients p ON p.patient_id = pr.patient_id
        JOIN doctors d ON d.doctor_id = pr.doctor_id
        ORDER BY pr.prescription_id
        """
    )
    rows = cursor.fetchall()
    conn.close()
    return rows


def book_appointment(patient_id, doctor_id, appointment_date, appointment_time, status="Pending"):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO appointments(patient_id, doctor_id, appointment_date, appointment_time, status)
        VALUES (?, ?, ?, ?, ?)
        """,
        (patient_id, doctor_id, appointment_date, appointment_time, status),
    )
    conn.commit()
    conn.close()


def get_appointments():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT
            a.appointment_id,
            p.name AS patient_name,
            d.doctor_name,
            a.appointment_date,
            a.appointment_time,
            a.status
        FROM appointments a
        JOIN patients p ON p.patient_id = a.patient_id
        JOIN doctors d ON d.doctor_id = a.doctor_id
        ORDER BY a.appointment_id
        """
    )
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_patient_names():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT patient_id, name FROM patients ORDER BY name")
    rows = cursor.fetchall()
    conn.close()
    return rows


def get_doctor_names():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT doctor_id, doctor_name FROM doctors ORDER BY doctor_name")
    rows = cursor.fetchall()
    conn.close()
    return rows


def total_patients():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM patients")
    total = cursor.fetchone()[0]
    conn.close()
    return total


def total_doctors():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM doctors")
    total = cursor.fetchone()[0]
    conn.close()
    return total


def total_appointments():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM appointments")
    total = cursor.fetchone()[0]
    conn.close()
    return total


def total_prescriptions():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM prescriptions")
    total = cursor.fetchone()[0]
    conn.close()
    return total
