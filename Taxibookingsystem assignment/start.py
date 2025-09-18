import tkinter as tk
from tkinter import Canvas
from PIL import Image, ImageTk
import os
import subprocess

class StartApp(tk.Tk):
    def __init__(self):
        super().__init__()

        # Configure main window properties
        self.title("Taxi Booking System")
        self.geometry("1000x600")
        self.configure(bg="light green")

        # Add a gradient background
        self.canvas = Canvas(self, width=1000, height=600, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.start_color = "#85C1E9"
        self.end_color = "#2E86C1"
        self.create_gradient()

        # Left Frame
        left_frame = tk.Frame(self.canvas, bg="light green", width=800)
        left_frame.place(relx=0, rely=0, relheight=1, relwidth=0.4)

        # Add logo to the left frame
        try:
            logo_image = Image.open("logo.png").resize((200, 200))
            logo_photo = ImageTk.PhotoImage(logo_image)
            logo_label = tk.Label(left_frame, image=logo_photo, bg="light green")
            logo_label.image = logo_photo
            logo_label.pack(pady=(40, 10))
        except FileNotFoundError:
            print("Error: logo.png not found.")

        # Add animated title text
        self.title_label = tk.Label(
            left_frame,
            text="My Cab",
            font=("Helvetica", 24, "bold"),
            fg="black",
            bg="light green"
        )
        self.title_label.pack(pady=(10, 20))
        self.animate_title_text()

        # Right Frame
        right_frame = tk.Frame(self.canvas, bg="light green")
        right_frame.place(relx=0.4, rely=0, relheight=1, relwidth=0.6)

        # Add taxi image
        current_dir = os.path.dirname(__file__)
        taxi_image_path = os.path.join(current_dir, "taxi.png")

        try:
            taxi_image = Image.open(taxi_image_path).resize((500, 350))
            taxi_photo = ImageTk.PhotoImage(taxi_image)
            taxi_label = tk.Label(right_frame, image=taxi_photo, bg="light green")
            taxi_label.image = taxi_photo
            taxi_label.place(relx=0.5, rely=0.4, anchor="center")
        except FileNotFoundError:
            print(f"Error: The file '{taxi_image_path}' was not found.")

        # Add "Start" button with hover effects
        self.start_button = tk.Button(
            right_frame,
            text="Start",
            width=15,
            height=2,
            font=("Arial", 16),
            fg="white",
            bg="black",
            relief="flat",
            command=self.start_action
        )
        self.start_button.place(relx=0.5, rely=0.85, anchor="center")
        self.add_button_hover_effect(self.start_button)

    def create_gradient(self):
        """Creates an animated gradient background."""
        self.canvas.delete("gradient")
        r1, g1, b1 = self.hex_to_rgb(self.start_color)
        r2, g2, b2 = self.hex_to_rgb(self.end_color)
        steps = 600
        for i in range(steps):
            r = int(r1 + (r2 - r1) * (i / steps))
            g = int(g1 + (g2 - g1) * (i / steps))
            b = int(b1 + (b2 - b1) * (i / steps))
            color = f"#{r:02x}{g:02x}{b:02x}"
            self.canvas.create_line(0, i, 1000, i, fill=color, tags="gradient")
        self.start_color, self.end_color = self.end_color, self.start_color
        self.after(50, self.create_gradient)

    def hex_to_rgb(self, hex_color):
        """Converts hex color to RGB."""
        hex_color = hex_color.lstrip("#")
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def animate_title_text(self):
        """Adds a pulsing animation to the title text."""
        current_size = self.title_label.cget("font").split()[1]
        new_size = 24 if int(current_size) > 24 else 26
        self.title_label.config(font=("Helvetica", new_size, "bold"))
        self.after(500, self.animate_title_text)

    def add_button_hover_effect(self, button):
        """Adds hover effects to the Start button."""
        def on_enter(e):
            button.config(bg="#4CAF50", fg="white")

        def on_leave(e):
            button.config(bg="black", fg="white")

        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    def start_action(self):
        """Function to open the login page."""
        try:
            subprocess.Popen(["python", "login.py"])
        except FileNotFoundError:
            print("Error: login.py not found.")
        self.destroy()

if __name__ == "__main__":
    app = StartApp()
    app.mainloop()
