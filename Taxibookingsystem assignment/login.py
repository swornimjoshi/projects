import tkinter as tk
from tkinter import messagebox
import mysql.connector
from customer_dashboard import MainDashboard
from driver_dash import DriverDashboard  # Ensure the correct import
from register_tb import RegisterPage
from admin_dashboard import AdminDashboard


class LoginPage:
    def __init__(self, root):
        self.root = root
        self.root.title("Login Page")  # Set the window title
        self.root.geometry("400x600")  # Set window size
        self.root.configure(bg="#DFF0D8")  # Set the background color

        # Header Frame: Contains the title text for the login page
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=100)
        header_frame.pack(fill="x")  # Make it fill horizontally

        header_label = tk.Label(
            header_frame,
            text="Welcome to Taxi Booking System",  # Heading of the page
            bg="#4CAF50",
            fg="#ffffff",  # White text color
            font=("Helvetica", 16, "bold")
        )
        header_label.pack(pady=30)  # Add padding around the header

        # Main Frame: Contains the login form
        main_frame = tk.Frame(self.root, bg="#ffffff", pady=20, padx=20, bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")  # Center the frame

        # Label for the Login section heading
        tk.Label(main_frame, text="Login", bg="#ffffff", font=("Helvetica", 20, "bold")).pack(pady=10)

        # Email Entry: Field for the user to enter email
        tk.Label(main_frame, text="Email:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.email_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30)
        self.email_entry.pack(pady=5)  # Add padding to the entry field

        # Password Entry: Field for the user to enter password
        tk.Label(main_frame, text="Password:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.password_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30, show="*")
        self.password_entry.pack(pady=5)

        # View Password Checkbox: Allows user to toggle password visibility
        self.show_password_var = tk.IntVar()  # Variable to track checkbox state
        show_password_check = tk.Checkbutton(
            main_frame,
            text="Show Password",  # Checkbox text
            variable=self.show_password_var,  # Variable to track state
            bg="#ffffff",
            font=("Helvetica", 10),
            command=self.toggle_password_visibility  # Command to toggle password visibility
        )
        show_password_check.pack(pady=5)

        # Login Button: When clicked, it triggers the login process
        login_button = tk.Button(
            main_frame,
            text="Login",
            bg="#4CAF50",  # Green background for login button
            fg="white",  # White text color
            font=("Helvetica", 14),
            width=20,
            relief="flat",
            command=self.perform_login  # Command to handle login
        )
        login_button.pack(pady=20)

        # Register Button: Opens the registration page when clicked
        register_button = tk.Button(
            main_frame,
            text="Register",
            bg="#FF5722",  # Orange background for register button
            fg="white",
            font=("Helvetica", 14),
            width=20,
            relief="flat",
            command=self.open_register_page  # Command to open the registration page
        )
        register_button.pack(pady=10)

    def toggle_password_visibility(self):
        """Toggle the visibility of the password field."""
        # If checkbox is checked, show the password, else hide it
        self.password_entry.config(show="" if self.show_password_var.get() else "*")

    def perform_login(self):
        """Handles the login process when the login button is clicked."""
        # Retrieve user input for email and password
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()

        # Ensure that both email and password fields are filled
        if not email or not password:
            messagebox.showwarning("Validation Error", "All fields are required!")  # Show warning if fields are empty
            return

        try:
            # Connect to the database
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Luffy@98",  # Replace with your MySQL password
                database="taxibookingsystem"  # Database to connect to
            )
            mycursor = mydb.cursor(dictionary=True)

            # Check if the user exists in the Users (Customer) table
            mycursor.execute("SELECT * FROM Users WHERE email = %s AND password = %s", (email, password))
            customer = mycursor.fetchone()
            if customer:
                # If customer is found, show success message and open customer dashboard
                messagebox.showinfo("Login Success", f"Welcome {customer['name']}!")
                self.open_dashboard(MainDashboard, customer['email'], customer['name'], customer['id'])
                return

            # Check if the user exists in the Driver table
            mycursor.execute("SELECT * FROM driver WHERE email = %s AND password = %s", (email, password))
            driver = mycursor.fetchone()
            if driver:
                # If driver is found, show success message and open driver dashboard
                messagebox.showinfo("Login Success", f"Welcome {driver['full_name']}!")
                self.open_dashboard(DriverDashboard, driver['email'], driver['full_name'], driver['id'])
                return

            # Check if the user exists in the Admin table
            mycursor.execute("SELECT * FROM admin WHERE email = %s AND password = %s", (email, password))
            admin = mycursor.fetchone()
            if admin:
                # If admin is found, show success message and open admin dashboard
                messagebox.showinfo("Login Success", f"Welcome {admin['full_name']} (Admin)!")
                self.open_dashboard(AdminDashboard, admin['email'], admin['full_name'], admin['aid'])
                return

            # If no user matches, show an error message
            messagebox.showerror("Login Failed", "Invalid email or password. Please try again.")

        except mysql.connector.Error as err:
            # Handle any database errors
            messagebox.showerror("Database Error", f"An error occurred: {err}")

        finally:
            if 'mydb' in locals():
                mydb.close()  # Ensure the database connection is closed

    def open_dashboard(self, DashboardClass, email, name, user_id):
        """Opens the specified dashboard window based on the user type."""
        self.root.destroy()  # Close the login window
        new_root = tk.Tk()  # Create a new root window for the dashboard
        DashboardClass(new_root, email, name, user_id)  # Pass user data to the appropriate dashboard class

    def open_register_page(self):
        """Opens the Registration Page when the user clicks 'Register'."""
        self.root.destroy()  # Close the login window
        new_root = tk.Tk()  # Create a new root window for the registration page
        RegisterPage(new_root)  # Open the registration page

# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    app = LoginPage(root)  # Create an instance of the LoginPage
    root.mainloop()  # Run the Tkinter event loop
