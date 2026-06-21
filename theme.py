import customtkinter as ctk
from tkinter import ttk

BG = "#0A0A0A"
CARD = "#141414"
SIDEBAR = "#111111"
TEXT = "#FFFFFF"
MUTED = "#A1A1AA"
BORDER = "#2A2A2A"
HOVER = "#202020"
BUTTON = "#141414"
BUTTON_HOVER = "#202020"
SUCCESS = "#16A34A"
DANGER = "#DC2626"


TITLE_FONT = ("Segoe UI", 30, "bold")
SUBTITLE_FONT = ("Segoe UI", 18, "bold")
BODY_FONT = ("Segoe UI", 12)
SMALL_FONT = ("Segoe UI", 10)


def style_treeview():
    style = ttk.Style()
    try:
        style.theme_use("clam")
    except Exception:
        pass

    style.configure(
        "Treeview",
        background=CARD,
        foreground=TEXT,
        fieldbackground=CARD,
        borderwidth=0,
        rowheight=34,
        font=("Segoe UI", 10),
    )
    style.map(
        "Treeview",
        background=[("selected", "#2A2A2A")],
        foreground=[("selected", "#FFFFFF")],
    )

    style.configure(
        "Treeview.Heading",
        background="#1A1A1A",
        foreground=TEXT,
        relief="flat",
        font=("Segoe UI", 10, "bold"),
    )
    style.map("Treeview.Heading", background=[("active", "#252525")])


def glass_card(parent):
    return ctk.CTkFrame(
        parent,
        fg_color=CARD,
        border_width=1,
        border_color=BORDER,
        corner_radius=20,
    )


def primary_button(parent, text, command):
    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=BUTTON,
        hover_color=BUTTON_HOVER,
        border_width=1,
        border_color=BORDER,
        text_color=TEXT,
        corner_radius=12,
        height=40,
    )


def success_button(parent, text, command):
    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=SUCCESS,
        hover_color="#15803D",
        text_color="white",
        corner_radius=12,
        height=40,
    )


def danger_button(parent, text, command):
    return ctk.CTkButton(
        parent,
        text=text,
        command=command,
        fg_color=DANGER,
        hover_color="#B91C1C",
        text_color="white",
        corner_radius=12,
        height=40,
    )


def modern_entry(parent, placeholder=""):
    return ctk.CTkEntry(
        parent,
        placeholder_text=placeholder,
        fg_color="#1A1A1A",
        border_color=BORDER,
        text_color=TEXT,
        height=40,
    )


def modern_combobox(parent, values):
    return ctk.CTkComboBox(
        parent,
        values=values,
        fg_color="#1A1A1A",
        border_color=BORDER,
        button_color="#252525",
        button_hover_color="#333333",
        dropdown_fg_color="#1A1A1A",
        dropdown_text_color=TEXT,
        height=40,
    )


def page_title(parent, text):
    return ctk.CTkLabel(
        parent,
        text=text,
        text_color=TEXT,
        font=ctk.CTkFont(size=30, weight="bold"),
    )


def stat_card(parent, title, value):
    card = glass_card(parent)
    ctk.CTkLabel(
        card,
        text=title,
        text_color=MUTED,
        font=ctk.CTkFont(size=13),
    ).pack(anchor="w", padx=20, pady=(15, 5))
    ctk.CTkLabel(
        card,
        text=str(value),
        text_color=TEXT,
        font=ctk.CTkFont(size=36, weight="bold"),
    ).pack(anchor="w", padx=20)
    return card
