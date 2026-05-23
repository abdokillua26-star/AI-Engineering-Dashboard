import customtkinter as ctk
import tkinter as tk
import math

class ProgressRing(ctk.CTkCanvas):

    def __init__(
        self,
        parent,
        size=220,
        progress=0,
        width=15
    ):

        super().__init__(
            parent,
            width=size,
            height=size,
            bg="#0F172A",
            highlightthickness=0
        )

        self.size = size
        self.progress = progress
        self.width = width

        self.draw()

    def set_progress(self, value):

        self.progress = value

        self.draw()

    def draw(self):

        self.delete("all")

        pad = 20

        # الخلفية
        self.create_oval(
            pad,
            pad,
            self.size - pad,
            self.size - pad,
            outline="#1E293B",
            width=self.width
        )

        # التقدم
        angle = 360 * self.progress

        self.create_arc(
            pad,
            pad,
            self.size - pad,
            self.size - pad,
            start=90,
            extent=-angle,
            style="arc",
            outline="#4ADE80",
            width=self.width,
            capstyle=tk.ROUND
        )
