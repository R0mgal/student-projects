import tkinter as tk
from magic8ball import get_reply
import customtkinter as ctk
from PIL import Image
from pathlib import Path


def ask_question():
    question = question_entry.get()
    reply = get_reply(question)
    answer_label.configure(text=reply)


ctk.set_appearance_mode("dark")
window = ctk.CTk(fg_color="#111424")
window.title("Magic 8 Ball")

ball_png = Image.open(Path(__file__).with_name("eight_ball.png"))
ball_image = ctk.CTkImage(dark_image=ball_png, size=(150, 150))
ball_label = ctk.CTkLabel(window, text="", image=ball_image)
ball_label.pack(pady=(20, 0))

label = ctk.CTkLabel(
    window,
    text="Ask a yes-or-no question:",
    text_color="#F4F4FA",
    font=("Segoe UI", 16, "bold"),
)
label.pack(anchor="w", padx=24, pady=(20, 0))

question_row = ctk.CTkFrame(window, fg_color="transparent")
question_row.pack(fill="x", padx=24, pady=8)

answer_panel = ctk.CTkFrame(window, fg_color="#23273E", corner_radius=14)
answer_panel.pack(fill="x", padx=24, pady=(8, 24))

question_entry = ctk.CTkEntry(
    question_row,
    width=280,
    height=40,
    corner_radius=10,
    fg_color="#171A2B",
    border_color="#66638D",
    text_color="#F4F4FA",
)
question_entry.pack(side="left", fill="x", expand=True)

ask_button = ctk.CTkButton(
    question_row,
    text="Ask",
    command=ask_question,
    fg_color="#7658E8",
    corner_radius=12,
    height=40,
)
ask_button.pack(side="left", padx=(10, 0))

answer_label = ctk.CTkLabel(
    answer_panel,
    text="",
    text_color="#F4F4FA",
    font=("Segoe UI", 18, "bold"),
)
answer_label.pack(padx=16, pady=14)

window.mainloop()
