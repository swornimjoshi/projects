import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector


class AssignedTripsViewer:
    """Class to display assigned trips for a specific driver."""

    def __init__(self, root, driver_id):
        """
        Initialize the Assigned Trips Viewer for a driver.
        
        Parameters:
        root (tk.Tk): Root window for the viewer.
        driver_id (int): The ID of the logged-in driver.
        """
        self.root = root  # Main window for viewing assigned trips
        self.driver_id = driver_id  # Driver's unique ID

        # Configure root window
        self.root.title("Assigned Trips")  # Set the window title
        self.root.geometry("900x500")  # Set window size
        self.root.configure(bg="#eafaf1")  # Light green background

        # Header Section
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=80)  # Green header
        header_frame.pack(fill="x")  # Fill horizontally
        tk.Label(
            header_frame,
            text="Assigned Trips",  # Label for the header
            font=("Helvetica", 24, "bold"),
            bg="#4CAF50",  # Header background color
            fg="white",  # White text
        ).pack(pady=20)  # Add padding around the label

        # Main Content Section (Treeview for displaying trips)
        content_frame = tk.Frame(self.root, bg="white", pady=20, padx=20)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Treeview Table for displaying trips
        self.trip_table = ttk.Treeview(
            content_frame,
            columns=("booking_id", "from_location", "to_location", "date", "time", "status"),
            show="headings",  # Display only headings
        )
        
        # Style configuration for the Treeview table
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"), background="#81C784", foreground="white")
        style.configure("Treeview", font=("Helvetica", 10), rowheight=30)

        # Define table columns
        self.trip_table.heading("booking_id", text="Booking ID")
        self.trip_table.heading("from_location", text="From Location")
        self.trip_table.heading("to_location", text="To Location")
        self.trip_table.heading("date", text="Date")
        self.trip_table.heading("time", text="Time")
        self.trip_table.heading("status", text="Status")

        # Set column width and alignment
        self.trip_table.column("booking_id", width=100, anchor="center")
        self.trip_table.column("from_location", width=200, anchor="w")
        self.trip_table.column("to_location", width=200, anchor="w")
        self.trip_table.column("date", width=120, anchor="center")
        self.trip_table.column("time", width=120, anchor="center")
        self.trip_table.column("status", width=120, anchor="center")

        self.trip_table.pack(fill="both", expand=True)  # Pack the table into the frame

        # Scrollbars for the table
        scrollbar_y = ttk.Scrollbar(content_frame, orient="vertical", command=self.trip_table.yview)
        scrollbar_x = ttk.Scrollbar(content_frame, orient="horizontal", command=self.trip_table.xview)
        self.trip_table.configure(yscroll=scrollbar_y.set, xscroll=scrollbar_x.set)

        # Pack scrollbars
        scrollbar_y.pack(side="right", fill="y")
        scrollbar_x.pack(side="bottom", fill="x")

        # Footer Section
        footer_frame = tk.Frame(self.root, bg="#388E3C", height=50)  # Darker green footer
        footer_frame.pack(side="bottom", fill="x")
        tk.Label(
            footer_frame,
            text="Driver Dashboard | Taxi Booking System",
            font=("Helvetica", 12, "italic"),
            bg="#388E3C",  # Footer background color
            fg="white",  # Footer text color
        ).pack(pady=10)  # Add padding around the footer label

        # Load Assigned Trips for the driver
        self.load_assigned_trips()

    def load_assigned_trips(self):
        """Fetches and displays the trips assigned to the driver."""
        try:
            # Connect to the MySQL database
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Luffy@98",  #your MySQL password
                database="taxibookingsystem",
            )
            mycursor = mydb.cursor()

            # Query to fetch trips assigned to the driver
            query = """
                SELECT booking_id, from_location, to_location, booking_date, booking_time, status
                FROM Bookings
                WHERE driver_id = %s
            """
            mycursor.execute(query, (self.driver_id,))
            trips = mycursor.fetchall()  # Fetch all trips assigned to the driver

            # Clear existing rows in the table
            for row in self.trip_table.get_children():
                self.trip_table.delete(row)

            # If no trips are assigned, show a message
            if not trips:
                messagebox.showinfo("No Assigned Trips", "No trips have been assigned to you.")
                return

            # Insert the fetched trips into the table
            for trip in trips:
                self.trip_table.insert("", "end", values=trip)

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred: {err}")  # Show database error message

        finally:
            if 'mydb' in locals():
                mydb.close()  # Close the database connection


class DriverDashboard:
    """Class for displaying the driver's dashboard with options."""

    def __init__(self, root, driver_email, driver_name, driver_id):
        """
        Initialize the Driver Dashboard.

        Parameters:
        root (tk.Tk): Root window for the dashboard.
        driver_email (str): The email of the logged-in driver.
        driver_name (str): The name of the logged-in driver.
        driver_id (int): The ID of the logged-in driver.
        """
        self.root = root  # Main window for the driver dashboard
        self.driver_email = driver_email  # Driver's email
        self.driver_name = driver_name  # Driver's name
        self.driver_id = driver_id  # Driver's unique ID

        self.root.title("Driver Dashboard")  # Set window title
        self.root.geometry("800x600")  # Set window size
        self.root.configure(bg="#d9fdd3")  # Light green background

        # Header Section (Driver dashboard title)
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=80)
        header_frame.pack(fill="x")  # Stretch across the top of the window
        tk.Label(
            header_frame,
            text="Driver Dashboard",  # Dashboard title
            font=("Helvetica", 18, "bold"),
            bg="#4CAF50",  # Header background color
            fg="white",  # White text
        ).pack(pady=20)  # Add padding

        # Main Content Section (Driver info and action buttons)
        main_frame = tk.Frame(self.root, bg="#ffffff", pady=20, padx=20, bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")  # Center the frame

        # Display Driver Information
        tk.Label(main_frame, text=f"Driver Name: {self.driver_name}", font=("Helvetica", 14)).pack(pady=10)
        tk.Label(main_frame, text=f"Driver ID: {self.driver_id}", font=("Helvetica", 14)).pack(pady=10)
        tk.Label(main_frame, text=f"Driver Email: {self.driver_email}", font=("Helvetica", 14)).pack(pady=10)

        # View Assigned Trips Button (Opens the Assigned Trips Viewer)
        available_trips_button = tk.Button(
            main_frame,
            text="View Assigned Trips",  # Button text
            bg="#4CAF50",  # Green button
            fg="white",  # White text
            font=("Helvetica", 14),
            width=20,  # Button width
            relief="flat",  # Flat button appearance
            command=self.view_assigned_trips,  # Opens the assigned trips window
        )
        available_trips_button.pack(pady=10)  # Add the button to the frame

        # Logout Button (Logs the driver out and closes the dashboard)
        logout_button = tk.Button(
            main_frame,
            text="Logout",  # Button text
            bg="#FF5722",  # Orange button
            fg="white",  # White text
            font=("Helvetica", 14),
            width=20,  # Button width
            relief="flat",  # Flat button appearance
            command=self.logout,  # Calls the logout method
        )
        logout_button.pack(pady=10)  # Add the button to the frame

    def view_assigned_trips(self):
        """Opens the Assigned Trips Viewer for the logged-in driver."""
        view_assigned_window = tk.Toplevel(self.root)  # Open a new window
        AssignedTripsViewer(view_assigned_window, driver_id=self.driver_id)

    def logout(self):
        """Logs the driver out and closes the dashboard."""
        self.root.destroy()  # Destroy the dashboard window


# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    driver_email = "driver@example.com"  # Sample driver email
    driver_name = "John Doe"  # Sample driver name
    driver_id = 1  # Sample driver ID (replace with actual ID)
    app = DriverDashboard(root, driver_email, driver_name, driver_id)
    root.mainloop()  # Start the Tkinter main loop
