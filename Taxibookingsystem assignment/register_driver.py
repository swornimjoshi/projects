import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import mysql.connector  # Import MySQL connector


class DriverRegistrationDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Driver Registration Dashboard")
        self.root.geometry("500x700")
        self.root.configure(bg="#f0f0f5")

        # Header Frame
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=100)
        header_frame.pack(fill="x")
        header_label = tk.Label(
            header_frame,
            text="Driver Registration",
            bg="#4CAF50",
            fg="#ffffff",
            font=("Helvetica", 18, "bold")
        )
        header_label.pack(pady=20)

        # Main Frame
        main_frame = tk.Frame(self.root, bg="#ffffff", padx=20, pady=20, bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(main_frame, text="Driver Registration Form", bg="#ffffff", font=("Helvetica", 16, "bold")).pack(pady=10)

        # Full Name Entry
        tk.Label(main_frame, text="Full Name:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.full_name_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=40)
        self.full_name_entry.pack(pady=5)

        # Username Entry
        tk.Label(main_frame, text="Username:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.username_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=40)
        self.username_entry.pack(pady=5)

        # Password Entry with Visibility Toggle
        tk.Label(main_frame, text="Password:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)

        # Frame to hold password entry and toggle button
        password_frame = tk.Frame(main_frame, bg="#ffffff")
        password_frame.pack(pady=5, anchor="w")

        self.password_var = tk.StringVar()
        self.password_entry = tk.Entry(password_frame, textvariable=self.password_var, font=("Helvetica", 12), bd=2, relief="solid", width=34, show="*")
        self.password_entry.grid(row=0, column=0, padx=(0, 5))

        # Variable to track password visibility state
        self.show_password = tk.BooleanVar(value=False)

        # Function to toggle password visibility
        def toggle_password():
            if self.show_password.get():
                self.password_entry.config(show="")
            else:
                self.password_entry.config(show="*")

        # Add a checkbox to toggle visibility
        toggle_button = tk.Checkbutton(
            password_frame,
            text="Show",
            variable=self.show_password,
            onvalue=True,
            offvalue=False,
            command=toggle_password,
            bg="#ffffff",
            font=("Helvetica", 10),
        )
        toggle_button.grid(row=0, column=1)

        # Contact Number Entry
        tk.Label(main_frame, text="Contact Number:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.contact_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=40)
        self.contact_entry.pack(pady=5)

        # Email Entry
        tk.Label(main_frame, text="Email:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.email_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=40)
        self.email_entry.pack(pady=5)

        # License Number Entry
        tk.Label(main_frame, text="License Number:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.license_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=40)
        self.license_entry.pack(pady=5)

        # Vehicle Registration Number Entry
        tk.Label(main_frame, text="Vehicle Registration Number:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.vehicle_reg_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=40)
        self.vehicle_reg_entry.pack(pady=5)

        # Gender Selection
        tk.Label(main_frame, text="Gender:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.gender_var = tk.StringVar(value="Select")
        gender_combobox = ttk.Combobox(
            main_frame,
            textvariable=self.gender_var,
            values=["Male", "Female", "Others"],
            state="readonly",
            font=("Helvetica", 12),
            width=37
        )
        gender_combobox.pack(pady=5)

        # Register Button
        register_button = tk.Button(
            main_frame,
            text="Register",
            bg="#4CAF50",
            fg="white",
            font=("Helvetica", 14),
            width=20,
            relief="flat",
            command=self.perform_registration
        )
        register_button.pack(pady=15)

        # Back to Dashboard Button
        back_button = tk.Button(
            main_frame,
            text="Back to Dashboard",
            bg="#f44336",
            fg="white",
            font=("Helvetica", 12),
            width=20,
            relief="flat",
            command=self.back_to_dashboard
        )
        back_button.pack(pady=5)

    def perform_registration(self):
        """Handles the registration process."""
        full_name = self.full_name_entry.get()
        username = self.username_entry.get()
        password = self.password_var.get()
        contact = self.contact_entry.get()
        email = self.email_entry.get()
        license_no = self.license_entry.get()
        vehicle_reg = self.vehicle_reg_entry.get()
        gender = self.gender_var.get()

        # Validation checks
        if not full_name or not username or not password or not contact or not email or not license_no or not vehicle_reg or gender == "Select":
            messagebox.showerror("Error", "All fields are required!")
            return

        if "@" not in email or "." not in email:
            messagebox.showerror("Error", "Please enter a valid email address.")
            return

        if len(contact) != 10 or not contact.isdigit():
            messagebox.showerror("Error", "Contact number must be 10 digits and numeric.")
            return

        try:
            # Connect to the database
            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Luffy@98",
                database="taxibookingsystem"
            )
            cursor = connection.cursor()

            # Insert data into the Driver table
            query = """
            INSERT INTO Driver (full_name, username, password, contact_number, email, license_number, vehicle_registration_number, gender)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, (full_name, username, password, contact, email, license_no, vehicle_reg, gender))
            connection.commit()

            messagebox.showinfo("Success", f"Driver {full_name} registered successfully!")
            self.clear_fields()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred: {err}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def clear_fields(self):
        """Clears all input fields after successful registration."""
        self.full_name_entry.delete(0, tk.END)
        self.username_entry.delete(0, tk.END)
        self.password_var.set("")
        self.contact_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.license_entry.delete(0, tk.END)
        self.vehicle_reg_entry.delete(0, tk.END)
        self.gender_var.set("Select")

    def back_to_dashboard(self):
        """Handles the back to dashboard action."""
        self.root.destroy()  # Close the current window
        print("Returning to dashboard...")  # Placeholder for actual navigation logic


# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    app = DriverRegistrationDashboard(root)
    root.mainloop()
