import customtkinter as ctk

from styles.theme import *
from progress_ring import ProgressRing


class StudyRoom:

    def __init__(self, app):
        self.app = app
        self.timer_label = None
        self.focus_entry = None
        self.break_entry = None

    def show(self):
        app = self.app

        for widget in app.content.winfo_children():
            widget.destroy()

        room = ctk.CTkFrame(app.content, fg_color="#0F172A")
        room.pack(fill="both", expand=True)

        title = ctk.CTkLabel(
            room,
            text="STUDY ROOM",
            font=("Segoe UI", 35, "bold"),
            text_color="#4ADE80"
        )
        title.pack(pady=30)

        self.timer_label = ctk.CTkLabel(
            room,
            text=app.format_time(app.remaining),
            font=("Segoe UI", 80, "bold")
        )
        self.timer_label.pack(pady=20)

        self.ring = ProgressRing(self)
        self.ring.pack(pady=20)

        settings = ctk.CTkFrame(room)
        settings.pack(pady=20)

        self.focus_entry = ctk.CTkEntry(
            settings,
            placeholder_text="Focus Minutes"
        )
        self.focus_entry.pack(side="left", padx=10)

        self.break_entry = ctk.CTkEntry(
            settings,
            placeholder_text="Break Minutes"
        )
        self.break_entry.pack(side="left", padx=10)

        apply_btn = ctk.CTkButton(
            settings,
            text="Apply",
            command=self.apply_times
        )
        apply_btn.pack(side="left", padx=10)

        controls = ctk.CTkFrame(room)
        controls.pack(pady=20)

        start_btn = ctk.CTkButton(
            controls,
            text="Start",
            command=self.start_timer
        )
        start_btn.pack(side="left", padx=10)

        pause_btn = ctk.CTkButton(
            controls,
            text="Pause",
            command=self.pause_timer
        )
        pause_btn.pack(side="left", padx=10)

        reset_btn = ctk.CTkButton(
            controls,
            text="Reset",
            command=self.reset_timer
        )
        reset_btn.pack(side="left", padx=10)

    def start_timer(self):
        self.app.running = True
        self.update_timer()

    def pause_timer(self):
        self.app.running = False

    def reset_timer(self):
        self.app.running = False
        self.app.remaining = self.app.focus_time
        self.timer_label.configure(text=self.app.format_time(self.app.remaining))
        self.ring.set_progress(1)

    def update_timer(self):
        app = self.app

        if app.running and app.remaining > 0:
            app.remaining -= 1
            self.timer_label.configure(text=app.format_time(app.remaining))

            ratio = app.remaining / app.focus_time
            self.ring.set_progress(ratio)

            green = int(255 * (1 - ratio))
            color = f"#00{green:02x}88"
            self.timer_label.configure(text_color=color)

            app.after(1000, self.update_timer)

    def apply_times(self):
        try:
            focus = int(self.focus_entry.get())
            brk = int(self.break_entry.get())

            self.app.focus_time = focus * 60
            self.app.break_time = brk * 60
            self.app.remaining = self.app.focus_time
            self.timer_label.configure(text=self.app.format_time(self.app.remaining))
            self.ring.set_progress(1)
        except:
            pass
