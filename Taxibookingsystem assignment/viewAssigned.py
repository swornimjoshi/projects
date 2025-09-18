import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector


class AssignedTripsViewer:
    def __init__(self, root, driver_id):
        self.root = root
        self.driver_id = driver_id

        # Configure root window
        self.root.title("Assigned Trips")
        self.root.geometry("900x500")
        self.root.configure(bg="#eafaf1")  # Light green background

        # Header Section
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=80)  # Green header
        header_frame.pack(fill="x")
        tk.Label(
            header_frame,
            text="Assigned Trips",
            font=("Helvetica", 24, "bold"),
            bg="#4CAF50",
            fg="white",
        ).pack(pady=20)

        # Main Content Section
        content_frame = tk.Frame(self.root, bg="white", pady=20, padx=20)
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Treeview Table for Assigned Trips
        self.trip_table = ttk.Treeview(
            content_frame,
            columns=("booking_id", "from_location", "to_location", "date", "time", "status"),
            show="headings",
        )
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Helvetica", 12, "bold"), background="#81C784", foreground="white")  # Light green headers
        style.configure("Treeview", font=("Helvetica", 10), rowheight=30)

        # Define Table Columns
        self.trip_table.heading("booking_id", text="Booking ID")
        self.trip_table.heading("from_location", text="From Location")
        self.trip_table.heading("to_location", text="To Location")
        self.trip_table.heading("date", text="Date")
        self.trip_table.heading("time", text="Time")
        self.trip_table.heading("status", text="Status")

        self.trip_table.column("booking_id", width=100, anchor="center")
        self.trip_table.column("from_location", width=200, anchor="w")
        self.trip_table.column("to_location", width=200, anchor="w")
        self.trip_table.column("date", width=120, anchor="center")
        self.trip_table.column("time", width=120, anchor="center")
        self.trip_table.column("status", width=120, anchor="center")

        self.trip_table.pack(fill="both", expand=True)

        # Scrollbars for the Table
        scrollbar_y = ttk.Scrollbar(content_frame, orient="vertical", command=self.trip_table.yview)
        scrollbar_x = ttk.Scrollbar(content_frame, orient="horizontal", command=self.trip_table.xview)
        self.trip_table.configure(yscroll=scrollbar_y.set, xscroll=scrollbar_x.set)

        scrollbar_y.pack(side="right", fill="y")
        scrollbar_x.pack(side="bottom", fill="x")

        # Footer Section
        footer_frame = tk.Frame(self.root, bg="#388E3C", height=50)  # Darker green footer
        footer_frame.pack(side="bottom", fill="x")
        tk.Label(
            footer_frame,
            text="Driver Dashboard | Taxi Booking System",
            font=("Helvetica", 12, "italic"),
            bg="#388E3C",
            fg="white",
        ).pack(pady=10)

        # Load Assigned Trips
        self.load_assigned_trips()

    def load_assigned_trips(self):
        """Fetches trips assigned to the driver and populates the table."""
        try:
            # Connect to MySQL database
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Luffy@98",  # Replace with your MySQL password
                database="taxibookingsystem"
            )
            mycursor = mydb.cursor()

            # Query to fetch assigned trips for the logged-in driver
            query = """
                SELECT booking_id, from_location, to_location, booking_date, booking_time, status
                FROM Bookings
                WHERE driver_id = %s
            """
            mycursor.execute(query, (self.driver_id,))
            trips = mycursor.fetchall()

            # Clear existing rows in the table
            for row in self.trip_table.get_children():
                self.trip_table.delete(row)

            # Insert fetched rows into the table
            for trip in trips:
                self.trip_table.insert("", "end", values=trip)

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred: {err}")

        finally:
            if 'mydb' in locals():
                mydb.close()


class DriverDashboard:
    def __init__(self, root, driver_email, driver_name, driver_id):
        self.root = root
        self.driver_email = driver_email
        self.driver_name = driver_name
        self.driver_id = driver_id

        self.root.title("Driver Dashboard")
        self.root.geometry("800x600")
        self.root.configure(bg="#d9fdd3")  # Light green background

        # Header Section
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=80)
        header_frame.pack(fill="x")
        tk.Label(
            header_frame,
            text="Driver Dashboard",
            font=("Helvetica", 18, "bold"),
            bg="#4CAF50",
            fg="white",
        ).pack(pady=20)

        # Main Content Section
        main_frame = tk.Frame(self.root, bg="#ffffff", pady=20, padx=20, bd=2, relief="groove")
        main_frame.place(relx=0.5, rely=0.5, anchor="center")

        # Driver Info
        tk.Label(main_frame, text=f"Driver Name: {self.driver_name}", font=("Helvetica", 14)).pack(pady=10)
        tk.Label(main_frame, text=f"Driver ID: {self.driver_id}", font=("Helvetica", 14)).pack(pady=10)
        tk.Label(main_frame, text=f"Driver Email: {self.driver_email}", font=("Helvetica", 14)).pack(pady=10)

        # Available Trips Button
        available_trips_button = tk.Button(
            main_frame,
            text="View Assigned Trips",
            bg="#4CAF50",
            fg="white",
            font=("Helvetica", 14),
            width=20,
            relief="flat",
            command=self.view_assigned_trips
        )
        available_trips_button.pack(pady=10)

        # Trip History Button
        trip_history_button = tk.Button(
            main_frame,
            text="View Trip History",
            bg="#2196F3",
            fg="white",
            font=("Helvetica", 14),
            width=20,
            relief="flat",
            command=self.view_trip_history
        )
        trip_history_button.pack(pady=10)

        # Logout Button
        logout_button = tk.Button(
            main_frame,
            text="Logout",
            bg="#FF5722",
            fg="white",
            font=("Helvetica", 14),
            width=20,
            relief="flat",
            command=self.logout
        )
        logout_button.pack(pady=10)

        # Footer Section
        footer_frame = tk.Frame(self.root, bg="#2E7D32", height=60)
        footer_frame.pack(side="bottom", fill="x")

        tk.Label(
            footer_frame,
            text=f"Name: {self.driver_name} | UID: {self.driver_id}",
            font=("Helvetica", 12, "italic"),
            bg="#2E7D32",
            fg="white",
        ).pack(pady=10)

    def view_assigned_trips(self):
        """Opens the Assigned Trips Viewer for the logged-in driver."""
        view_assigned_window = tk.Toplevel(self.root)  # Create a new window
        AssignedTripsViewer(view_assigned_window, driver_id=self.driver_id)  # Pass the driver_id to AssignedTripsViewer

    def view_trip_history(self):
        """Fetches and displays the driver's trip history."""
        try:
            # Connect to the database
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Luffy@98",  # Replace with your MySQL password
                database="taxibookingsystem"
            )
            mycursor = mydb.cursor()

            mycursor.execute("SELECT * FROM trips WHERE driver_id = %s", (self.driver_id,))
            trip_history = mycursor.fetchall()

            if trip_history:
                trip_history_message = "\n".join([f"Trip ID: {trip[0]} | From: {trip[1]} | To: {trip[2]}" for trip in trip_history])
                messagebox.showinfo("Trip History", trip_history_message)
            else:
                messagebox.showinfo("No History", "You haven't completed any trips yet.")

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred: {err}")

        finally:
            if 'mydb' in locals():
                mydb.close()

    def logout(self):
        """Logs the driver out and closes the dashboard."""
        self.root.destroy()  # Close the driver dashboard window


# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    driver_email = "driver@example.com"
    driver_name = "John Doe"
    driver_id = 1  # Replace with actual driver ID
    app = DriverDashboard(root, driver_email, driver_name, driver_id)
    root.mainloop()
