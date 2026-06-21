import customtkinter as ctk

from database import total_appointments, total_doctors, total_patients, total_prescriptions
from theme import BG, glass_card, page_title, stat_card


def create_settings_page(parent):
    frame = ctk.CTkFrame(parent, fg_color=BG)

    page_title(frame, "Settings").pack(anchor="w", padx=20, pady=(20, 10))

    info = glass_card(frame)
    info.pack(fill="x", padx=20, pady=10)

    ctk.CTkLabel(
        info,
        text="Health Clinic Management System",
        font=ctk.CTkFont(size=20, weight="bold"),
    ).pack(anchor="w", padx=20, pady=(20, 4))

    ctk.CTkLabel(
        info,
        text="Version 1.0",
        font=ctk.CTkFont(size=13),
    ).pack(anchor="w", padx=20, pady=2)

    ctk.CTkLabel(
        info,
        text="Built with Python, SQLite, and CustomTkinter",
        font=ctk.CTkFont(size=13),
    ).pack(anchor="w", padx=20, pady=(2, 20))

    stats = ctk.CTkFrame(frame, fg_color="transparent")
    stats.pack(fill="x", padx=20, pady=10)

    stat_card(stats, "Patients", total_patients()).pack(side="left", fill="x", expand=True, padx=(0, 10))
    stat_card(stats, "Doctors", total_doctors()).pack(side="left", fill="x", expand=True, padx=10)
    stat_card(stats, "Appointments", total_appointments()).pack(side="left", fill="x", expand=True, padx=10)
    stat_card(stats, "Prescriptions", total_prescriptions()).pack(side="left", fill="x", expand=True, padx=(10, 0))

    return frame
