import customtkinter as ctk
from tkinter import messagebox, ttk

from database import add_patient, delete_patient, get_patients, search_patient, total_patients, update_patient
from theme import BG, glass_card, modern_combobox, modern_entry, page_title, primary_button, stat_card
from utils import clear_entries, show_error, show_success, validate_age, validate_nonempty, validate_phone


def create_patients_page(parent):
    frame = ctk.CTkFrame(parent, fg_color=BG)

    page_title(frame, "Patient Management").pack(anchor="w", padx=20, pady=(20, 10))

    stats = ctk.CTkFrame(frame, fg_color="transparent")
    stats.pack(fill="x", padx=20, pady=(0, 10))
    stat_card(stats, "Total Patients", total_patients()).pack(side="left", fill="x", expand=True, padx=(0, 10))
    stat_card(stats, "Records Ready", "Manage").pack(side="left", fill="x", expand=True, padx=(10, 0))

    form = glass_card(frame)
    form.pack(fill="x", padx=20, pady=10)

    patient_id = modern_entry(form, "Patient ID")
    name = modern_entry(form, "Full Name")
    age = modern_entry(form, "Age")
    gender = modern_combobox(form, ["Male", "Female", "Other"])
    phone = modern_entry(form, "Phone Number")
    address = modern_entry(form, "Address")

    patient_id.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
    name.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
    age.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
    gender.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
    phone.grid(row=2, column=0, padx=10, pady=10, sticky="ew")
    address.grid(row=2, column=1, padx=10, pady=10, sticky="ew")
    form.grid_columnconfigure(0, weight=1)
    form.grid_columnconfigure(1, weight=1)

    search_row = ctk.CTkFrame(frame, fg_color="transparent")
    search_row.pack(fill="x", padx=20, pady=(10, 0))
    search_entry = modern_entry(search_row, "Search by ID or name")
    search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

    buttons = ctk.CTkFrame(frame, fg_color="transparent")
    buttons.pack(fill="x", padx=20, pady=(12, 0))

    table_card = glass_card(frame)
    table_card.pack(fill="both", expand=True, padx=20, pady=20)

    columns = ("ID", "Name", "Age", "Gender", "Phone", "Address")
    tree = ttk.Treeview(table_card, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=140, anchor="center")
    tree.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_table(rows=None):
        tree.delete(*tree.get_children())
        source = rows if rows is not None else get_patients()
        for row in source:
            tree.insert("", "end", values=row)

    def clear_form():
        clear_entries([patient_id, name, age, phone, address])
        gender.set("Male")
        patient_id.focus_set()

    def fill_from_selection(event=None):
        selected = tree.selection()
        if not selected:
            return
        values = tree.item(selected[0])["values"]
        if not values:
            return
        clear_form()
        patient_id.insert(0, values[0])
        name.insert(0, values[1])
        age.insert(0, values[2])
        gender.set(values[3])
        phone.insert(0, values[4])
        address.insert(0, values[5])

    def validate_fields():
        if not validate_nonempty(patient_id.get()):
            return show_error("Patient ID is required.", patient_id)
        if not patient_id.get().strip().isdigit():
            return show_error("Patient ID must contain numbers only.", patient_id)
        if not validate_nonempty(name.get()):
            return show_error("Patient name is required.", name)
        if not validate_age(age.get()):
            return show_error("Age must be between 1 and 120.", age)
        if not validate_phone(phone.get()):
            return show_error("Phone number must contain 7 to 15 digits.", phone)
        if not validate_nonempty(address.get()):
            return show_error("Address is required.", address)
        return True

    def add_patient_gui():
        if not validate_fields():
            return
        try:
            add_patient(
                int(patient_id.get().strip()),
                name.get().strip(),
                int(age.get().strip()),
                gender.get().strip() or "Other",
                phone.get().strip(),
                address.get().strip(),
            )
            show_success("Patient added successfully.")
            refresh_table()
            clear_form()
        except Exception as e:
            show_error(str(e))

    def update_patient_gui():
        if not validate_fields():
            return
        try:
            update_patient(
                int(patient_id.get().strip()),
                name.get().strip(),
                int(age.get().strip()),
                gender.get().strip() or "Other",
                phone.get().strip(),
                address.get().strip(),
            )
            show_success("Patient updated successfully.")
            refresh_table()
        except Exception as e:
            show_error(str(e))

    def delete_patient_gui():
        if not validate_nonempty(patient_id.get()) or not patient_id.get().strip().isdigit():
            return show_error("Enter a valid patient ID first.", patient_id)
        try:
            patient = search_patient(patient_id.get().strip())
            if not patient:
                return show_error("Patient not found.", patient_id)
            if messagebox.askyesno("Confirm Delete", "Delete this patient?"):
                delete_patient(int(patient_id.get().strip()))
                show_success("Patient deleted successfully.")
                refresh_table()
                clear_form()
        except Exception as e:
            show_error(str(e))

    def search_gui():
        query = search_entry.get().strip()
        if not query:
            refresh_table()
            return
        patient = search_patient(query)
        if not patient:
            show_error("No patient found.", search_entry)
            refresh_table([])
            return
        refresh_table([patient])

    search_entry.bind("<Return>", lambda event: search_gui())

    tree.bind("<<TreeviewSelect>>", fill_from_selection)

    primary_button(buttons, "Add Patient", add_patient_gui).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Update", update_patient_gui).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Delete", delete_patient_gui).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Search", search_gui).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Show All", lambda: refresh_table()).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Clear", clear_form).pack(side="left", padx=5, pady=5)

    gender.set("Male")
    refresh_table()
    return frame
