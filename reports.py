import customtkinter as ctk

from database import get_appointments, get_doctors, get_patients, get_prescriptions
from theme import BG, glass_card, page_title, primary_button


def create_reports_page(parent):
    frame = ctk.CTkFrame(parent, fg_color=BG)

    page_title(frame, "Reports").pack(anchor="w", padx=20, pady=(20, 10))

    box_card = glass_card(frame)
    box_card.pack(fill="both", expand=True, padx=20, pady=20)

    textbox = ctk.CTkTextbox(box_card, height=500)
    textbox.pack(fill="both", expand=True, padx=10, pady=10)

    def write_rows(title, rows):
        textbox.configure(state="normal")
        textbox.delete("1.0", "end")
        textbox.insert("end", f"{title}\n\n")
        for row in rows:
            textbox.insert("end", f"{row}\n")
        textbox.configure(state="disabled")

    def show_patients():
        write_rows("PATIENT REPORT", get_patients())

    def show_doctors():
        write_rows("DOCTOR REPORT", get_doctors())

    def show_appointments():
        write_rows("APPOINTMENT REPORT", get_appointments())

    def show_prescriptions():
        write_rows("PRESCRIPTION REPORT", get_prescriptions())

    button_frame = ctk.CTkFrame(frame, fg_color="transparent")
    button_frame.pack(fill="x", padx=20, pady=(0, 10))

    primary_button(button_frame, "Patients", show_patients).pack(side="left", padx=5, pady=5)
    primary_button(button_frame, "Doctors", show_doctors).pack(side="left", padx=5, pady=5)
    primary_button(button_frame, "Appointments", show_appointments).pack(side="left", padx=5, pady=5)
    primary_button(button_frame, "Prescriptions", show_prescriptions).pack(side="left", padx=5, pady=5)

    textbox.configure(state="normal")
    textbox.insert("end", "Choose a report button to display records here.")
    textbox.configure(state="disabled")
    return frame
