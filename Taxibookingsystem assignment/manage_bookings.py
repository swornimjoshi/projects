import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

class AssignDriverDashboard:
    def __init__(self, root):
        """
        Initialize the window for assigning drivers to bookings.
        
        Parameters:
        root (tk.Tk): The main Tkinter window to display the UI.
        """
        self.root = root
        self.root.title("Assign Drivers to Bookings")
        self.root.geometry("800x600")
        self.root.configure(bg="#f5f5f5")

        # Database connection details
        self.db_config = {
            "host": "localhost",
            "user": "root",
            "password": "Luffy@98",
            "database": "taxibookingsystem"
        }

        # Header Label
        tk.Label(self.root, text="Assign Drivers to Bookings", font=("Arial", 24, "bold"), bg="#4CAF50", fg="white").pack(fill=tk.X, pady=10)

        # Bookings Table
        self.tree = ttk.Treeview(self.root, columns=("Booking ID", "User ID", "From", "To", "Date", "Time", "Status"), show="headings")
        self.tree.heading("Booking ID", text="Booking ID")
        self.tree.heading("User ID", text="User ID")
        self.tree.heading("From", text="From")
        self.tree.heading("To", text="To")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Time", text="Time")
        self.tree.heading("Status", text="Status")
        self.tree.column("Booking ID", width=80)
        self.tree.column("User ID", width=80)
        self.tree.column("From", width=150)
        self.tree.column("To", width=150)
        self.tree.column("Date", width=100)
        self.tree.column("Time", width=100)
        self.tree.column("Status", width=100)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Load bookings
        self.load_bookings()

        # Driver Assignment Section
        assign_frame = tk.Frame(self.root, bg="#f5f5f5")
        assign_frame.pack(fill=tk.X, padx=20, pady=10)

        # Driver Selection Label
        tk.Label(assign_frame, text="Select Driver:", font=("Arial", 14), bg="#f5f5f5").pack(side=tk.LEFT, padx=5)

        # Driver Dropdown (Combobox)
        self.driver_combobox = ttk.Combobox(assign_frame, font=("Arial", 14), width=20, state="readonly")
        self.driver_combobox.pack(side=tk.LEFT, padx=5)

        # Load available drivers
        self.load_drivers()

        # Assign Button
        assign_button = tk.Button(assign_frame, text="Assign Driver", font=("Arial", 14), bg="#4CAF50", fg="white", command=self.assign_driver)
        assign_button.pack(side=tk.LEFT, padx=10)

        # Back Button
        back_button = tk.Button(self.root, text="Back to Dashboard", font=("Arial", 14), bg="#FF5722", fg="white", command=self.back_to_dashboard)
        back_button.pack(pady=20)

    def load_bookings(self):
        """
        Load pending bookings into the Treeview.
        """
        try:
            connection = mysql.connector.connect(**self.db_config)
            cursor = connection.cursor()
            query = "SELECT booking_id, user_id, from_location, to_location, booking_date, booking_time, status FROM Bookings WHERE status = 'Pending'"
            cursor.execute(query)
            bookings = cursor.fetchall()
            for row in self.tree.get_children():
                self.tree.delete(row)
            for booking in bookings:
                self.tree.insert("", tk.END, values=booking)
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error loading bookings: {err}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def load_drivers(self):
        """
        Load available drivers into the Combobox.
        """
        try:
            connection = mysql.connector.connect(**self.db_config)
            cursor = connection.cursor()
            query = "SELECT id FROM Driver"
            cursor.execute(query)
            drivers = cursor.fetchall()
            driver_ids = [str(driver[0]) for driver in drivers]
            self.driver_combobox['values'] = driver_ids
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error loading drivers: {err}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def assign_driver(self):
        """
        Assign a selected driver to a booking.
        """
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("No Selection", "Please select a booking to assign a driver.")
            return

        driver_id = self.driver_combobox.get()
        if not driver_id:
            messagebox.showerror("Invalid Input", "Please select a driver from the dropdown.")
            return

        booking_id = self.tree.item(selected_item, "values")[0]

        try:
            connection = mysql.connector.connect(**self.db_config)
            cursor = connection.cursor()
            cursor.execute("SELECT id FROM Driver WHERE id = %s", (driver_id,))
            driver = cursor.fetchone()
            if not driver:
                messagebox.showerror("Driver Not Found", f"No driver found with ID {driver_id}.")
                return

            update_query = "UPDATE Bookings SET driver_id = %s, status = 'In Progress' WHERE booking_id = %s"
            cursor.execute(update_query, (driver_id, booking_id))
            connection.commit()
            messagebox.showinfo("Success", f"Driver ID {driver_id} assigned to Booking ID {booking_id}.")
            self.load_bookings()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error assigning driver: {err}")
        finally:
            if connection.is_connected():
                cursor.close()
                connection.close()

    def back_to_dashboard(self):
        """
        Close the current window and return to the dashboard.
        """
        self.root.destroy()

# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    app = AssignDriverDashboard(root)
    root.mainloop()
