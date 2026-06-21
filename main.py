import customtkinter as ctk

from database import connect_db, create_tables
from patients import create_patients_page
from doctors import create_doctors_page
from appointments import create_appointments_page
from prescriptions import create_prescriptions_page
from reports import create_reports_page
from settings import create_settings_page
from theme import BG, CARD, BORDER, MUTED, SIDEBAR, TEXT, HOVER, style_treeview, stat_card


def get_count(table_name):
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(f"SELECT COUNT(*) FROM {table_name}")
    total = cur.fetchone()[0]
    conn.close()
    return total


def build_app():
    create_tables()
    style_treeview()
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = ctk.CTk()
    app.title("Health Clinic Management System")
    app.geometry("1400x850")
    app.minsize(1280, 760)
    app.configure(fg_color=BG)

    pages = {}
    nav_buttons = {}

    main_container = ctk.CTkFrame(app, fg_color=BG)
    main_container.pack(fill="both", expand=True)

    sidebar = ctk.CTkFrame(main_container, width=250, fg_color=SIDEBAR, corner_radius=0)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    content_area = ctk.CTkFrame(main_container, fg_color=BG)
    content_area.pack(side="left", fill="both", expand=True)

    logo_wrap = ctk.CTkFrame(sidebar, fg_color="transparent")
    logo_wrap.pack(fill="x", padx=18, pady=(28, 28))

    ctk.CTkLabel(
        logo_wrap,
        text="HEALTH\nCLINIC",
        text_color=TEXT,
        justify="left",
        font=ctk.CTkFont(size=30, weight="bold"),
    ).pack(anchor="w")

    ctk.CTkLabel(
        logo_wrap,
        text="Management System",
        text_color=MUTED,
        justify="left",
        font=ctk.CTkFont(size=12),
    ).pack(anchor="w", pady=(4, 0))

    dashboard_page = ctk.CTkFrame(content_area, fg_color=BG)
    pages["Dashboard"] = dashboard_page

    welcome_card = ctk.CTkFrame(
        dashboard_page,
        fg_color=CARD,
        border_width=1,
        border_color=BORDER,
        corner_radius=24,
    )
    welcome_card.pack(fill="x", pady=(0, 18))

    ctk.CTkLabel(
        welcome_card,
        text="Welcome Back",
        text_color=TEXT,
        font=ctk.CTkFont(size=30, weight="bold"),
    ).pack(anchor="w", padx=24, pady=(22, 4))

    ctk.CTkLabel(
        welcome_card,
        text="Health Clinic Management System",
        text_color=MUTED,
        font=ctk.CTkFont(size=15),
    ).pack(anchor="w", padx=24)

    ctk.CTkLabel(
        welcome_card,
        text="Manage patients, doctors, appointments, and prescriptions from one place.",
        text_color=MUTED,
        font=ctk.CTkFont(size=13),
    ).pack(anchor="w", padx=24, pady=(4, 22))

    stats_frame = ctk.CTkFrame(dashboard_page, fg_color="transparent")
    stats_frame.pack(fill="x")

    stat_card(stats_frame, "Patients", get_count("patients")).pack(side="left", fill="x", expand=True, padx=8)
    stat_card(stats_frame, "Doctors", get_count("doctors")).pack(side="left", fill="x", expand=True, padx=8)
    stat_card(stats_frame, "Appointments", get_count("appointments")).pack(side="left", fill="x", expand=True, padx=8)
    stat_card(stats_frame, "Prescriptions", get_count("prescriptions")).pack(side="left", fill="x", expand=True, padx=8)

    activity_card = ctk.CTkFrame(
        dashboard_page,
        fg_color=CARD,
        border_width=1,
        border_color=BORDER,
        corner_radius=24,
    )
    activity_card.pack(fill="both", expand=True, pady=18)

    ctk.CTkLabel(
        activity_card,
        text="Recent Activity",
        text_color=TEXT,
        font=ctk.CTkFont(size=22, weight="bold"),
    ).pack(anchor="w", padx=24, pady=(20, 10))

    activity_text = (
        "• Patient records available\n"
        "• Doctor records available\n"
        "• Appointment management active\n"
        "• Prescription system active"
    )

    ctk.CTkLabel(
        activity_card,
        text=activity_text,
        justify="left",
        text_color=MUTED,
        font=ctk.CTkFont(size=14),
    ).pack(anchor="w", padx=24, pady=(0, 22))

    pages["Patients"] = create_patients_page(content_area)
    pages["Doctors"] = create_doctors_page(content_area)
    pages["Appointments"] = create_appointments_page(content_area)
    pages["Prescriptions"] = create_prescriptions_page(content_area)
    pages["Reports"] = create_reports_page(content_area)
    pages["Settings"] = create_settings_page(content_area)

    current_page = None

    def show_page(page_name):
        nonlocal current_page
        for page in pages.values():
            page.pack_forget()

        pages[page_name].pack(fill="both", expand=True, padx=20, pady=20)

        for name, button in nav_buttons.items():
            button.configure(fg_color="#1A1A1A" if name == page_name else "transparent")

        current_page = page_name

    def create_nav_button(page_name):
        button = ctk.CTkButton(
            sidebar,
            text=page_name,
            height=46,
            fg_color="transparent",
            hover_color=HOVER,
            anchor="w",
            text_color=TEXT,
            corner_radius=14,
            font=ctk.CTkFont(size=14, weight="bold"),
            command=lambda: show_page(page_name),
        )
        button.pack(fill="x", padx=14, pady=5)
        nav_buttons[page_name] = button

    for item in ["Dashboard", "Patients", "Doctors", "Appointments", "Prescriptions", "Reports", "Settings"]:
        create_nav_button(item)

    show_page("Dashboard")
    return app


def main():
    app = build_app()
    app.mainloop()


if __name__ == "__main__":
    main()
