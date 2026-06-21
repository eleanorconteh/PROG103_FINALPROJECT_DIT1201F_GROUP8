import customtkinter as ctk
from tkinter import ttk

from database import add_doctor, get_doctors, total_doctors
from theme import BG, glass_card, modern_entry, page_title, primary_button, stat_card
from utils import clear_entries, show_error, show_success, validate_nonempty, validate_phone


def create_doctors_page(parent):
    frame = ctk.CTkFrame(parent, fg_color=BG)

    page_title(frame, "Doctor Management").pack(anchor="w", padx=20, pady=(20, 10))

    stats = ctk.CTkFrame(frame, fg_color="transparent")
    stats.pack(fill="x", padx=20, pady=(0, 10))
    stat_card(stats, "Total Doctors", total_doctors()).pack(side="left", fill="x", expand=True)

    form = glass_card(frame)
    form.pack(fill="x", padx=20, pady=10)

    doctor_id = modern_entry(form, "Doctor ID")
    doctor_name = modern_entry(form, "Doctor Name")
    specialization = modern_entry(form, "Specialization")
    phone = modern_entry(form, "Phone Number")

    doctor_id.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
    doctor_name.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
    specialization.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
    phone.grid(row=1, column=1, padx=10, pady=10, sticky="ew")
    form.grid_columnconfigure(0, weight=1)
    form.grid_columnconfigure(1, weight=1)

    search_row = ctk.CTkFrame(frame, fg_color="transparent")
    search_row.pack(fill="x", padx=20, pady=(10, 0))
    search_entry = modern_entry(search_row, "Search doctor")
    search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

    table_card = glass_card(frame)
    table_card.pack(fill="both", expand=True, padx=20, pady=20)

    columns = ("ID", "Name", "Specialization", "Phone")
    tree = ttk.Treeview(table_card, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=180, anchor="center")
    tree.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh_table(rows=None):
        tree.delete(*tree.get_children())
        source = rows if rows is not None else get_doctors()
        for row in source:
            tree.insert("", "end", values=row)

    def clear_form():
        clear_entries([doctor_id, doctor_name, specialization, phone])
        doctor_id.focus_set()

    def fill_from_selection(event=None):
        selected = tree.selection()
        if not selected:
            return
        values = tree.item(selected[0])["values"]
        if not values:
            return
        clear_form()
        doctor_id.insert(0, values[0])
        doctor_name.insert(0, values[1])
        specialization.insert(0, values[2])
        phone.insert(0, values[3])

    def add_doctor_gui():
        if not validate_nonempty(doctor_id.get()):
            return show_error("Doctor ID is required.", doctor_id)
        if not doctor_id.get().strip().isdigit():
            return show_error("Doctor ID must contain numbers only.", doctor_id)
        if not validate_nonempty(doctor_name.get()):
            return show_error("Doctor name is required.", doctor_name)
        if not validate_nonempty(specialization.get()):
            return show_error("Specialization is required.", specialization)
        if not validate_phone(phone.get()):
            return show_error("Phone number must contain 7 to 15 digits.", phone)
        try:
            add_doctor(
                int(doctor_id.get().strip()),
                doctor_name.get().strip(),
                specialization.get().strip(),
                phone.get().strip(),
            )
            show_success("Doctor added successfully.")
            refresh_table()
            clear_form()
        except Exception as e:
            show_error(str(e))

    def search_gui():
        query = search_entry.get().strip().lower()
        if not query:
            refresh_table()
            return
        rows = [row for row in get_doctors() if query in " ".join(map(str, row)).lower()]
        refresh_table(rows)

    tree.bind("<<TreeviewSelect>>", fill_from_selection)

    buttons = ctk.CTkFrame(frame, fg_color="transparent")
    buttons.pack(fill="x", padx=20)
    primary_button(buttons, "Add Doctor", add_doctor_gui).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Search", search_gui).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Show All", lambda: refresh_table()).pack(side="left", padx=5, pady=5)
    primary_button(buttons, "Clear", clear_form).pack(side="left", padx=5, pady=5)

    refresh_table()
    return frame
