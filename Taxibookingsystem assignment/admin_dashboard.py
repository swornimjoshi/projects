import tkinter as tk
from tkinter import messagebox
from register_driver import DriverRegistrationDashboard  
from manage_bookings import AssignDriverDashboard  

class AdminDashboard:
    def __init__(self, root, admin_email, admin_name, admin_id):
        """
        Initialize the Admin Dashboard.
        """
        # Set up the main window (root) for the admin dashboard
        self.root = root
        self.root.title("Admin Dashboard")  # Set the window title
        self.root.geometry("800x600")  # Set the window size
        self.root.configure(bg="#e6ffe6")  # Light green background

        # Store admin details for later use
        self.admin_email = admin_email
        self.admin_name = admin_name
        self.admin_id = admin_id

        # Header Section with the title "Admin Dashboard"
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=80)
        header_frame.pack(fill="x")  # Fill the top of the window
        tk.Label(
            header_frame,
            text="Admin Dashboard",
            font=("Helvetica", 18, "bold"),
            bg="#4CAF50",
            fg="white",
        ).pack(pady=20)

        # Admin Info Section (Displays admin details like name, ID, and email)
        admin_info_frame = tk.Frame(self.root, bg="#ffffff", pady=20, padx=20, bd=2, relief="groove")
        admin_info_frame.pack(pady=20)
        tk.Label(admin_info_frame, text=f"Admin Name: {self.admin_name}", font=("Helvetica", 14)).pack(pady=10)
        tk.Label(admin_info_frame, text=f"Admin ID: {self.admin_id}", font=("Helvetica", 14)).pack(pady=10)
        tk.Label(admin_info_frame, text=f"Admin Email: {self.admin_email}", font=("Helvetica", 14)).pack(pady=10)

        # Driver Registration Section with button to open Driver Registration
        register_frame = tk.Frame(self.root, bg="#e6ffe6", pady=15)
        register_frame.pack(fill=tk.X, padx=30)
        register_label = tk.Label(register_frame, text="Driver Registration", font=("Helvetica", 18, "bold"), bg="#e6ffe6")
        register_label.pack(side=tk.LEFT, padx=10)
        register_button = tk.Button(register_frame, text="Register", font=("Helvetica", 14), bg="#4CAF50", fg="white",
                                     padx=20, pady=5, command=self.register_driver)  # Button to open driver registration
        register_button.pack(side=tk.RIGHT, padx=10)

        # Booking Management Section with button to open Booking Management
        manage_frame = tk.Frame(self.root, bg="#e6ffe6", pady=15)
        manage_frame.pack(fill=tk.X, padx=30)
        manage_label = tk.Label(manage_frame, text="Manage Bookings", font=("Helvetica", 18, "bold"), bg="#e6ffe6")
        manage_label.pack(side=tk.LEFT, padx=10)
        manage_button = tk.Button(manage_frame, text="Manage", font=("Helvetica", 14), bg="#FF5722", fg="white",
                                   padx=20, pady=5, command=self.manage_bookings)  # Button to open booking management
        manage_button.pack(side=tk.RIGHT, padx=10)

        # Logout Button Section
        logout_frame = tk.Frame(self.root, bg="#e6ffe6", pady=20)
        logout_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=30)
        logout_button = tk.Button(logout_frame, text="Logout", font=("Helvetica", 14), bg="#f44336", fg="white",
                                   padx=20, pady=5, command=self.logout)
        logout_button.pack(pady=10)

    # Method to open the Driver Registration Dashboard
    def register_driver(self):
        """Opens the Driver Registration Dashboard."""
        reg_window = tk.Toplevel(self.root)  # Open a new top-level window
        DriverRegistrationDashboard(reg_window)  # Initialize DriverRegistrationDashboard in the new window

    # Method to open the Booking Management Dashboard
    def manage_bookings(self):
        """Opens the Booking Management Dashboard."""
        manage_window = tk.Toplevel(self.root)  # Open a new top-level window
        AssignDriverDashboard(manage_window)  # Initialize AssignDriverDashboard in the new window

    # Method to handle logout
    def logout(self):
        """Handles the logout process."""
        confirm = messagebox.askyesno("Logout", "Are you sure you want to logout?")
        if confirm:
            self.root.destroy()

# Testing the Admin Dashboard
if __name__ == "__main__":
    root = tk.Tk()  # Create the main window
    app = AdminDashboard(root, "admin@example.com", "Admin Name", 1)  # Initialize the dashboard with sample data
    root.mainloop()  # Run the application
