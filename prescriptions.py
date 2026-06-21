import customtkinter as ctk
from tkinter import ttk

from database import add_prescription, get_doctor_names, get_patient_names, get_prescriptions, total_prescriptions
from theme import BG, glass_card, modern_combobox, modern_entry, page_title, primary_button, stat_card
from utils import clear_entries, show_error, show_success, validate_date, validate_nonempty


def create_prescriptions_page(parent):
    frame = ctk.CTkFrame(parent, fg_color=BG)

    page_title(frame, "Prescription Management").pack(anchor="w", padx=20, pady=(20, 10))

    stats = ctk.CTkFrame(frame, fg_color="transparent")
    stats.pack(fill="x", padx=20, pady=(0, 10))
    stat_card(stats, "Total Prescriptions", total_prescriptions()).pack(side="left", fill="x", expand=True)

    form = glass_card(frame)
    form.pack(fill="x", padx=20, pady=10)

    patient_combo = modern_combobox(form, [])
    doctor_combo = modern_combobox(form, [])
    medicine_entry = modern_entry(form, "Medicine")
    dosage_entry = modern_entry(form, "Dosage")
    date_entry = modern_entry(form, "YYYY-MM-DD")

    patient_combo.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
    doctor_combo.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
    medicine_entry.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
    dosage_entry.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
    date_entry.grid(row=2, column=0, padx=10, pady=10, sticky="ew")
    form.grid_columnconfigure(0, weight=1)
    form.grid_columnconfigure(1, weight=1)

    table_card = glass_card(frame)
    table_card.pack(fill="both", expand=True, padx=20, pady=20)

    columns = ("ID", "Patient", "Doctor", "Medicine", "Dosage", "Date")
    tree = ttk.Treeview(table_card, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150, anchor="center")
    tree.pack(fill="both", expand=True, padx=10, pady=10)

    def load_dropdowns():
        patient_combo.configure(values=[f"{pid} - {name}" for pid, name in get_patient_names()])
        doctor_combo.configure(values=[f"{did} - {name}" for did, name in get_doctor_names()])

    def refresh_table():
        tree.delete(*tree.get_children())
        for row in get_prescriptions():
            tree.insert("", "end", values=row)

    def add_gui():
        if not validate_nonempty(patient_combo.get()):
            return show_error("Select a patient.", patient_combo)
        if not validate_nonempty(doctor_combo.get()):
            return show_error("Select a doctor.", doctor_combo)
        if not validate_nonempty(medicine_entry.get()):
            return show_error("Medicine is required.", medicine_entry)
        if not validate_nonempty(dosage_entry.get()):
            return show_error("Dosage is required.", dosage_entry)
        if not validate_date(date_entry.get()):
            return show_error("Enter a valid date in YYYY-MM-DD format.", date_entry)

        try:
            patient_id = int(patient_combo.get().split(" - ", 1)[0])
            doctor_id = int(doctor_combo.get().split(" - ", 1)[0])
            add_prescription(
                patient_id,
                doctor_id,
                medicine_entry.get().strip(),
                dosage_entry.get().strip(),
                date_entry.get().strip(),
            )
            show_success("Prescription added successfully.")
            refresh_table()
            clear_entries([medicine_entry, dosage_entry, date_entry])
        except Exception as e:
            show_error(str(e))

    buttons = ctk.CTkFrame(frame, fg_color="transparent")
    buttons.pack(fill="x", padx=20)
    primary_button(buttons, "Add Prescription", add_gui).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Refresh", refresh_table).pack(side="left", padx=5, pady=5)

    load_dropdowns()
    refresh_table()
    return frame
