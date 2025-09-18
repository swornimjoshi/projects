import tkinter as tk
from tkinter import messagebox
from booking import bookingPAge
from view_allbooking import ViewBookingsGUI
from cancle_booking import CancelBookingGUI


class MainDashboard:
    """Main dashboard for customers."""

    def __init__(self, root, customer_email, customer_name, customer_id):
        """
        Initialize the customer dashboard.
        
        Parameters:
        root (tk.Tk): Root window for the dashboard.
        customer_email (str): The email of the logged-in customer.
        customer_name (str): The name of the logged-in customer.
        customer_id (int): The ID of the logged-in customer.
        """
        self.root = root  # Main window for the dashboard
        self.customer_email = customer_email  # Customer's email
        self.customer_name = customer_name  # Customer's name
        self.customer_id = customer_id  # Customer's unique ID

        self.root.title("Customer Dashboard")  # Set window title
        self.root.geometry("800x600")  # Set window size
        self.root.configure(bg="#d9fdd3")  # Light green background

        # Header Section (Title Bar)
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=80)  # Green header frame
        header_frame.pack(fill="x")  # Stretch across the window
        tk.Label(
            header_frame,
            text="Customer Dashboard",  # Label text for the header
            font=("Helvetica", 18, "bold"),
            bg="#4CAF50",
            fg="white",  # White text color
        ).pack(pady=20)  # Add padding around the label

        # Main Content Section (Where the customer's information and buttons are displayed)
        main_frame = tk.Frame(self.root, bg="#ffffff", pady=20, padx=20, bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")  # Center the main frame

        # Display Customer Information (Name, ID, and Email)
        tk.Label(main_frame, text=f"Customer Name: {self.customer_name}", font=("Helvetica", 14)).pack(pady=10)
        tk.Label(main_frame, text=f"Customer ID: {self.customer_id}", font=("Helvetica", 14)).pack(pady=10)
        tk.Label(main_frame, text=f"Customer Email: {self.customer_email}", font=("Helvetica", 14)).pack(pady=10)

        # Book a Ride Button (Navigates to booking page)
        book_button = tk.Button(
            main_frame,
            text="Book a Ride",  # Button text
            bg="#4CAF50",  # Green button
            fg="white",  # White text
            font=("Helvetica", 14),
            width=20,  # Set button width
            relief="flat",  # Flat button appearance
            command=self.book_ride  # Calls the book_ride method
        )
        book_button.pack(pady=10)  # Adds the button to the main frame

        # View Bookings Button (Shows the customer's booking history)
        view_button = tk.Button(
            main_frame,
            text="View Bookings",  # Button text
            bg="#2196F3",  # Blue button
            fg="white",  # White text
            font=("Helvetica", 14),
            width=20,  # Set button width
            relief="flat",  # Flat button appearance
            command=self.view_bookings  # Calls the view_bookings method
        )
        view_button.pack(pady=10)  # Adds the button to the main frame

        # Cancel Booking Button (Opens the cancel booking page)
        cancel_button = tk.Button(
            main_frame,
            text="Cancel Booking",  # Button text
            bg="#FF5722",  # Orange button
            fg="white",  # White text
            font=("Helvetica", 14),
            width=20,  # Set button width
            relief="flat",  # Flat button appearance
            command=self.cancel_booking  # Calls the cancel_booking method
        )
        cancel_button.pack(pady=10)  # Adds the button to the main frame

        # Logout Button (Logs out the customer and closes the dashboard)
        logout_button = tk.Button(
            main_frame,
            text="Logout",  # Button text
            bg="#FF5722",  # Orange button
            fg="white",  # White text
            font=("Helvetica", 14),
            width=20,  # Set button width
            relief="flat",  # Flat button appearance
            command=self.logout  # Calls the logout method
        )
        logout_button.pack(pady=10)  # Adds the button to the main frame

        # Footer Section (Displays customer info at the bottom)
        footer_frame = tk.Frame(self.root, bg="#2E7D32", height=60)  # Green footer
        footer_frame.pack(side="bottom", fill="x")  # Position it at the bottom

        # Footer Label (Customer name and ID shown in the footer)
        tk.Label(
            footer_frame,
            text=f"Name: {self.customer_name} | UID: {self.customer_id}",
            font=("Helvetica", 12, "italic"),
            bg="#2E7D32",
            fg="white",  # White text in the footer
        ).pack(pady=10)  # Adds padding around the footer label

    def book_ride(self):
        """Opens the booking page."""
        # Create a new top-level window for the booking page and call the bookingPAge class
        booking_window = tk.Toplevel(self.root)
        bookingPAge(booking_window)

    def view_bookings(self):
        """Fetches and displays customer's bookings."""
        # Create a new top-level window for viewing bookings and call the UserBookings class
        view_booking_window = tk.Toplevel(self.root)
        ViewBookingsGUI(view_booking_window)

    def cancel_booking(self):
        """Opens the cancel booking page."""
        # Create a new top-level window for canceling bookings and call the CancelBookingGUI class
        cancle_booking_window = tk.Toplevel(self.root)
        CancelBookingGUI(cancle_booking_window)

    def logout(self):
        """Logs the customer out and closes the dashboard window."""
        self.root.destroy()  # Close the main dashboard window
        messagebox.showinfo("Logout", "You have been logged out successfully.")  # Show logout confirmation

# Main Application
if __name__ == "__main__":
    # Create the main window and initialize the MainDashboard class
    root = tk.Tk()
    app = MainDashboard(root, "customer@example.com", "John Doe", 1)
    root.mainloop()  # Start the main event loop of the GUI
