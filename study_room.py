import customtkinter as ctk

class StudyRoom(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)

        self.pack(fill="both", expand=True)

        self.colors = [
            "#0F172A",
            "#132238",
            "#16324F",
            "#1B4332"
        ]

        self.color_index = 0

        self.configure(
            fg_color=self.colors[self.color_index]
        )

        self.create_ui()

        self.animate_background()

    def create_ui(self):

        self.title = ctk.CTkLabel(
            self,
            text="STUDY ROOM",
            font=("Segoe UI", 40, "bold"),
            text_color="#4ADE80"
        )

        self.title.pack(pady=40)

        self.timer = ctk.CTkLabel(
            self,
            text="25:00",
            font=("Segoe UI", 90, "bold")
        )

        self.timer.pack(pady=40)

        controls = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        controls.pack(pady=20)

        start_btn = ctk.CTkButton(
            controls,
            text="Start"
        )

        start_btn.pack(side="left", padx=10)

        pause_btn = ctk.CTkButton(
            controls,
            text="Pause"
        )

        pause_btn.pack(side="left", padx=10)

        reset_btn = ctk.CTkButton(
            controls,
            text="Reset"
        )

        reset_btn.pack(side="left", padx=10)

    def animate_background(self):

        self.color_index += 1

        if self.color_index >= len(self.colors):
            self.color_index = 0

        self.configure(
            fg_color=self.colors[self.color_index]
        )

        self.after(
            3000,
            self.animate_background
        )
