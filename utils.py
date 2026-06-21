from tkinter import messagebox
from datetime import datetime


def show_success(message, widget=None):
    messagebox.showinfo("Success", message)
    if widget is not None:
        widget.focus_set()
    return True


def show_error(message, widget=None):
    messagebox.showerror("Error", message)
    if widget is not None:
        widget.focus_set()
    return False


def validate_phone(phone):
    phone = str(phone).strip()
    return phone.isdigit() and 7 <= len(phone) <= 15


def validate_age(age):
    try:
        age = int(str(age).strip())
        return 1 <= age <= 120
    except Exception:
        return False


def validate_date(date_text):
    try:
        datetime.strptime(str(date_text).strip(), "%Y-%m-%d")
        return True
    except Exception:
        return False


def validate_time(time_text):
    try:
        datetime.strptime(str(time_text).strip(), "%H:%M")
        return True
    except Exception:
        return False


def validate_nonempty(value):
    return bool(str(value).strip())


def clear_entries(entries):
    for entry in entries:
        entry.delete(0, "end")
