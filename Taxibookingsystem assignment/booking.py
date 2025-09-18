import tkinter as tk
from tkinter import messagebox
from tkcalendar import Calendar
import mysql.connector


class bookingPAge:

    def __init__(self, root):
        # Initialize the main application window
        self.root = root
        self.root.title("Customer Dashboard")  # Set the window title
        self.root.geometry("500x750")  # Set the window size
        self.root.configure(bg="#4CAF50")  # Set background color

        # Set up the database connection
        self.setup_database()

        # Header Frame (Title section)
        header_frame = tk.Frame(self.root, bg="#388E3C", height=100)
        header_frame.pack(fill="x")

        # Label for header
        header_label = tk.Label(
            header_frame,
            text="Taxi Booking System - Customer Dashboard",  # Dashboard title
            bg="#388E3C",
            fg="white",
            font=("Helvetica", 16, "bold")
        )
        header_label.pack(pady=30)

        # Main Frame (Form area for booking)
        main_frame = tk.Frame(self.root, bg="#e6ffe6", pady=0, padx=20, bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")  # Center the frame

        tk.Label(main_frame, text="Book Your Taxi", bg="#ffffff", font=("Helvetica", 20, "bold")).pack(pady=10)

        # From Entry (Pickup location)
        tk.Label(main_frame, text="From (Pickup Location):", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.from_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30)
        self.from_entry.pack(pady=5)

        # To Entry (Drop-off location)
        tk.Label(main_frame, text="To (Drop-off Location):", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.to_entry = tk.Entry(main_frame, font=("Helvetica", 12), bd=2, relief="solid", width=30)
        self.to_entry.pack(pady=5)

        # Booking Date (Calendar widget for selecting date)
        tk.Label(main_frame, text="Select Booking Date:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.calendar = Calendar(main_frame, font=("Helvetica", 12), selectmode='day')
        self.calendar.pack(pady=5)

        # Booking Time (Dropdowns for selecting hour and minute)
        tk.Label(main_frame, text="Select Booking Time (HH:MM):", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        time_frame = tk.Frame(main_frame, bg="#ffffff")
        time_frame.pack(pady=5)

        self.hour_var = tk.StringVar(value="12")  # Default hour value
        self.minute_var = tk.StringVar(value="00")  # Default minute value

        hours = [f"{h:02}" for h in range(24)]  # List of hours from 00 to 23
        minutes = [f"{m:02}" for m in range(0, 60, 5)]  # List of minutes from 00 to 55 in 5-minute intervals

        # Hour dropdown
        tk.Label(time_frame, text="Hour:", bg="#ffffff", font=("Helvetica", 10)).grid(row=0, column=0)
        hour_dropdown = tk.OptionMenu(time_frame, self.hour_var, *hours)
        hour_dropdown.grid(row=0, column=1)

        # Minute dropdown
        tk.Label(time_frame, text="Minute:", bg="#ffffff", font=("Helvetica", 10)).grid(row=0, column=2)
        minute_dropdown = tk.OptionMenu(time_frame, self.minute_var, *minutes)
        minute_dropdown.grid(row=0, column=3)

        # Payment Type (Radio buttons for Cash or Online)
        tk.Label(main_frame, text="Payment Type:", bg="#ffffff", font=("Helvetica", 12)).pack(anchor="w", pady=5)
        self.payment_type_var = tk.StringVar(value="Cash")  # Default payment type is "Cash"
        payment_frame = tk.Frame(main_frame, bg="#ffffff")
        payment_frame.pack(pady=5)

        # Cash button
        cash_button = tk.Radiobutton(
            payment_frame, text="Cash", variable=self.payment_type_var, value="Cash", bg="#ffffff", font=("Helvetica", 10)
        )
        cash_button.grid(row=0, column=0, padx=10)

        # Online button
        online_button = tk.Radiobutton(
            payment_frame, text="Online", variable=self.payment_type_var, value="Online", bg="#ffffff", font=("Helvetica", 10)
        )
        online_button.grid(row=0, column=1, padx=10)

        # Confirm Booking Button (Submit booking)
        confirm_button = tk.Button(
            main_frame,
            text="Confirm Booking",
            bg="#388E3C",
            fg="white",
            font=("Helvetica", 14),
            width=20,
            relief="flat",
            command=self.confirm_booking  # Calls confirm_booking() when clicked
        )
        confirm_button.pack(pady=20)

        # Back to Dashboard Button (Navigate back to the main dashboard)
        back_button = tk.Button(
            main_frame,
            text="Back to Dashboard",
            bg="#f44336",
            fg="white",
            font=("Helvetica", 12),
            width=20,
            relief="flat",
            command=self.back_to_dashboard  # Calls back_to_dashboard() when clicked
        )
        back_button.pack(pady=10)

    def setup_database(self):
        """Sets up the MySQL database connection and table."""
        # Connect to the MySQL database
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",  # Database username
            password="Luffy@98",  # Database password
            database="taxibookingsystem"  # Database name
        )
        self.cursor = self.conn.cursor()  # Create a cursor object for executing queries

    def confirm_booking(self):
        """Handles the booking confirmation."""
        # Retrieve data from input fields
        from_location = self.from_entry.get()
        to_location = self.to_entry.get()
        booking_date = self.calendar.get_date()  # Get selected booking date
        booking_time = f"{self.hour_var.get()}:{self.minute_var.get()}"  # Format booking time
        payment_type = self.payment_type_var.get()  # Get selected payment type

        user_id = 1  # Example user ID; replace with actual user session ID

        # Check if all fields are filled
        if not from_location or not to_location:
            messagebox.showerror("Error", "All fields are required!")  # Show error message if fields are empty
            return

        try:
            # Insert booking data into the Bookings table in the database
            query = """
                INSERT INTO Bookings (user_id, from_location, to_location, booking_date, booking_time, payment_type, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            self.cursor.execute(
                query, 
                (user_id, from_location, to_location, booking_date, booking_time, payment_type, 'Pending')  # 'Pending' status
            )
            self.conn.commit()  # Commit the transaction
            messagebox.showinfo("Booking Confirmed", "Your booking has been saved successfully!")  # Show success message
            self.clear_fields()  # Clear input fields after booking

        except mysql.connector.Error as err:
            # Show error message if database query fails
            messagebox.showerror("Error", f"An error occurred: {err}")

    def clear_fields(self):
        """Clears all input fields after booking."""
        # Clear all input fields to reset the form
        self.from_entry.delete(0, tk.END)
        self.to_entry.delete(0, tk.END)
        self.hour_var.set("12")  # Reset hour to default value
        self.minute_var.set("00")  # Reset minute to default value
        self.payment_type_var.set("Cash")  # Reset payment type to default value

    def back_to_dashboard(self):
        """Handles the back to dashboard action."""
        # Close the database connection and window before navigating back
        self.cursor.close()
        self.conn.close()
        self.root.destroy()  # Destroy the current window
        print("Returning to the main dashboard...")  # Placeholder for actual navigation logic


# Main Application
if __name__ == "__main__":
    root = tk.Tk()  # Create the main window
    app = bookingPAge(root)  # Initialize the booking page
    root.mainloop()  # Run the application
