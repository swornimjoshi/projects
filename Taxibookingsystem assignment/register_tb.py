import tkinter as tk
from tkinter import messagebox
import mysql.connector


class RegisterPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Register Page")  # Set the title of the registration window
        self.root.geometry("400x600")  # Set window size
        self.root.configure(bg="#e6ffe6")  # Light green background for the page

        # Header Frame: Contains the page title
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=100)
        header_frame.pack(fill="x")  # Fill the header frame horizontally

        # Header Label: Title text of the registration page
        header_label = tk.Label(
            header_frame,
            text="Create Your Account",  # Text on the header
            bg="#4CAF50",  # Green background
            fg="#ffffff",  # White text color
            font=("Helvetica", 20, "bold")  # Bold font style
        )
        header_label.pack(pady=30)  # Add padding around the header

        # Main Frame: Contains the registration form fields
        main_frame = tk.Frame(self.root, bg="#ffffff", pady=20, padx=20, bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")  # Center the frame on the screen

        # Registration title label
        tk.Label(main_frame, text="Register", bg="#ffffff", font=("Helvetica", 22, "bold")).pack(pady=10)

        # Name Entry Field
        tk.Label(main_frame, text="Name:", bg="#ffffff", font=("Helvetica", 12, "bold")).pack(anchor="w", pady=5)
        self.name_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30)
        self.name_entry.pack(pady=5)

        # Email Entry Field
        tk.Label(main_frame, text="Email:", bg="#ffffff", font=("Helvetica", 12, "bold")).pack(anchor="w", pady=5)
        self.email_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30)
        self.email_entry.pack(pady=5)

        # Phone Number Entry Field
        tk.Label(main_frame, text="Phone Number:", bg="#ffffff", font=("Helvetica", 12, "bold")).pack(anchor="w", pady=5)
        self.phone_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30)
        self.phone_entry.pack(pady=5)

        # Password Entry Field
        tk.Label(main_frame, text="Password:", bg="#ffffff", font=("Helvetica", 12, "bold")).pack(anchor="w", pady=5)
        self.password_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30, show="*")
        self.password_entry.pack(pady=5)

        # Confirm Password Entry Field
        tk.Label(main_frame, text="Confirm Password:", bg="#ffffff", font=("Helvetica", 12, "bold")).pack(anchor="w", pady=5)
        self.confirm_password_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30, show="*")
        self.confirm_password_entry.pack(pady=5)

        # Checkbox to toggle password visibility
        self.show_password_var = tk.IntVar()  # Variable to track checkbox state
        show_password_check = tk.Checkbutton(
            main_frame,
            text="Show Passwords",  # Checkbox text
            variable=self.show_password_var,  # Variable to track state
            bg="#ffffff",
            font=("Helvetica", 10),  # Font style for the checkbox
            command=self.toggle_password_visibility  # Command to toggle password visibility
        )
        show_password_check.pack(pady=5)

        # Register Button: When clicked, triggers the registration process
        register_button = tk.Button(
            main_frame,
            text="Register",  # Button text
            bg="#4CAF50",  # Green background for the button
            fg="white",  # White text color
            font=("Helvetica", 14, "bold"),  # Bold font for button
            width=20,
            relief="flat",
            command=self.perform_registration  # Command to initiate the registration process
        )
        register_button.pack(pady=20)

    def toggle_password_visibility(self):
        """Toggle the visibility of the password and confirm password fields."""
        # If the checkbox is checked, show the password, otherwise hide it
        if self.show_password_var.get():
            self.password_entry.config(show="")  # Show password
            self.confirm_password_entry.config(show="")  # Show confirm password
        else:
            self.password_entry.config(show="*")  # Hide password
            self.confirm_password_entry.config(show="*")  # Hide confirm password

    def perform_registration(self):
        """Handles the registration process when the 'Register' button is clicked."""
        # Get the user inputs for name, email, phone, password, and confirm password
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        password = self.password_entry.get().strip()
        confirm_password = self.confirm_password_entry.get().strip()

        # Validation checks to ensure all fields are filled and data is valid
        if not name or not email or not password or not confirm_password or not phone:
            messagebox.showerror("Error", "All fields are required!")  # Show error if fields are empty
            return

        if "@" not in email or "." not in email:
            messagebox.showerror("Error", "Please enter a valid email address.")  # Validate email format
            return

        if len(phone) != 10 or not phone.isdigit():
            messagebox.showerror("Error", "Phone number must be 10 digits long and numeric.")  # Validate phone number
            return

        if password != confirm_password:
            messagebox.showerror("Error", "Passwords do not match. Please enter the same password.")  # Check for matching passwords
            return

        try:
            # Connect to MySQL database to insert user data
            conn = mysql.connector.connect(
                host="localhost",  # Database host
                user="root",  # Database username
                password="Luffy@98",  # Database password
                database="TaxiBookingSystem"  # Name of the database
            )
            cursor = conn.cursor()

            # SQL query to insert the new user into the Users table
            query = """
                INSERT INTO Users (name, email, password, phone)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query, (name, email, password, phone))  # Execute the query with user data
            conn.commit()  # Commit the transaction to save the data

            messagebox.showinfo("Registration Success", f"Account created for {name}!")  # Show success message
            self.navigate_to_login()  # Navigate to the login page

        except mysql.connector.IntegrityError as err:
            # Handle specific errors such as duplicate email
            if "email" in str(err):
                messagebox.showerror("Error", "Email already exists. Please use a different email.")
            else:
                messagebox.showerror("Database Error", f"Error: {err}")

        except mysql.connector.Error as err:
            # Handle general database errors
            messagebox.showerror("Database Error", f"Error: {err}")

        finally:
            if 'conn' in locals() and conn.is_connected():
                cursor.close()  # Close the cursor
                conn.close()  # Close the connection to the database

    def navigate_to_login(self):
        """Navigates to the Login Page and closes the registration window."""
        self.root.destroy()  # Close the current registration window
        from login import LoginPage  # Import the LoginPage class
        new_root = tk.Tk()  # Create a new Tk instance for the Login Page
        LoginPage(new_root)  # Open the LoginPage

# Main Application
if __name__ == "__main__":
    root = tk.Tk()  # Create the main window
    app = RegisterPage(root)  # Create an instance of RegisterPage
    root.mainloop()  # Start the Tkinter event loop
