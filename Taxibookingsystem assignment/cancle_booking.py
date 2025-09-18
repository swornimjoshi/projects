import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector


class CancelBookingGUI:

    def __init__(self, root):
        # Initialize the main application window
        self.root = root
        self.root.title("Cancel Booking")  # Set window title
        self.root.geometry("400x300")  # Set window size
        self.root.configure(bg="#f5f5f5")  # Set background color

        # Set up the database connection
        self.setup_database()

        # Header Label (title at the top of the window)
        header_label = tk.Label(
            self.root,
            text="Cancel a Booking",  # Title text
            bg="#4CAF50",  # Green background for the header
            fg="white",  # White text color
            font=("Helvetica", 16, "bold"),
            pady=10  # Padding around the label
        )
        header_label.pack(fill="x")  # Fill the width of the window with the header label

        # Main Frame (where the main content of the window is placed)
        main_frame = tk.Frame(self.root, bg="#ffffff", pady=20, padx=20, bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")  # Center the main frame

        # Booking ID Label and Dropdown (select booking to cancel)
        tk.Label(main_frame, text="Select Booking ID:", bg="#ffffff", font=("Helvetica", 12)).grid(row=0, column=0, pady=10, sticky="w")
        self.booking_id_var = tk.StringVar()  # Variable to store the selected booking ID
        self.booking_dropdown = ttk.Combobox(main_frame, textvariable=self.booking_id_var, font=("Helvetica", 12), state="readonly")
        self.booking_dropdown.grid(row=0, column=1, pady=10, padx=10)
        self.load_bookings()  # Load the available bookings into the dropdown

        # Cancel Button (click to cancel the selected booking)
        cancel_button = tk.Button(
            main_frame,
            text="Cancel Booking",  # Button text
            bg="#f44336",  # Red background to signify cancel action
            fg="white",  # White text color
            font=("Helvetica", 12),
            width=15,  # Set button width
            relief="flat",  # Remove 3D effect for a flat button
            command=self.cancel_booking  # Calls cancel_booking method when clicked
        )
        cancel_button.grid(row=1, column=0, columnspan=2, pady=20)

        # Back Button (navigate back to the main dashboard)
        back_button = tk.Button(
            main_frame,
            text="Back",  # Button text
            bg="#4CAF50",  # Green background for back button
            fg="white",  # White text color
            font=("Helvetica", 12),
            width=15,
            relief="flat",  # Flat button design
            command=self.back_to_dashboard  # Calls back_to_dashboard method when clicked
        )
        back_button.grid(row=2, column=0, columnspan=2, pady=10)

    def setup_database(self):
        """Sets up the MySQL database connection."""
        # Establish a connection to the MySQL database
        self.conn = mysql.connector.connect(
            host="localhost",  # Host address for MySQL
            user="root",  # Database username
            password="Luffy@98",  # Database password
            database="taxibookingsystem"  # Database name
        )
        self.cursor = self.conn.cursor()  # Create a cursor object to interact with the database

    def load_bookings(self):
        """Loads all bookings that are not already canceled into the dropdown."""
        try:
            # Query to fetch all booking IDs where the status is not 'Canceled'
            query = "SELECT booking_id FROM Bookings WHERE status != 'Canceled'"
            self.cursor.execute(query)  # Execute the query
            bookings = [str(row[0]) for row in self.cursor.fetchall()]  # Fetch results and convert to string list
            self.booking_dropdown['values'] = bookings  # Set the values of the dropdown to the list of booking IDs

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error fetching bookings: {err}")  # Show error message if something goes wrong

    def cancel_booking(self):
        """Cancels the selected booking."""
        booking_id = self.booking_id_var.get()  # Get the selected booking ID

        # Check if no booking is selected
        if not booking_id:
            messagebox.showerror("Error", "Please select a booking to cancel.")  # Show error if no booking is selected
            return

        try:
            # Query to update the booking status to 'Canceled'
            query = "UPDATE Bookings SET status = 'Canceled' WHERE booking_id = %s"
            self.cursor.execute(query, (booking_id,))  # Execute the query
            self.conn.commit()  # Commit the transaction to save the changes

            # Confirmation message to the user
            messagebox.showinfo("Success", f"Booking ID {booking_id} has been successfully canceled.")

            # Refresh the dropdown to update the list of bookings
            self.load_bookings()

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error canceling booking: {err}")  # Show error message if something goes wrong

    def back_to_dashboard(self):
        """Handles the back-to-dashboard action."""
        # Close the database connection and the current window
        self.cursor.close()
        self.conn.close()
        self.root.destroy()  # Destroy the current window to return to the main dashboard
        print("Returning to the main dashboard...")  # Placeholder for actual navigation logic


# Main Application
if __name__ == "__main__":
    root = tk.Tk()  # Create the main window
    app = CancelBookingGUI(root)  # Initialize the cancel booking GUI
    root.mainloop()  # Start the application's main loop
