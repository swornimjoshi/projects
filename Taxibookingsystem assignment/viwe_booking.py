import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

class UserBookings:
    def __init__(self, root, user_id, back_to_dashboard_callback):
        """Initialize the User Bookings window."""
        self.root = root
        self.user_id = user_id
        self.back_to_dashboard_callback = back_to_dashboard_callback
        self.root.title("My Bookings")
        self.root.geometry("800x600")
        self.root.configure(bg="#f5f5f5")

        # Header Frame
        header_frame = tk.Frame(self.root, bg="#4CAF50", height=80)
        header_frame.pack(fill="x")
        tk.Label(
            header_frame,
            text="My Bookings",
            font=("Helvetica", 18, "bold"),
            bg="#4CAF50",
            fg="white",
        ).pack(pady=20)

        # Table Frame
        table_frame = tk.Frame(self.root, bg="#ffffff", padx=10, pady=10, relief="groove", bd=2)
        table_frame.pack(pady=20, fill="both", expand=True)

        # Scrollbars
        self.scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        self.scroll_y = ttk.Scrollbar(table_frame, orient="vertical")

        # Bookings Table
        self.bookings_table = ttk.Treeview(
            table_frame,
            columns=("booking_id", "pickup", "drop", "status"),
            xscrollcommand=self.scroll_x.set,
            yscrollcommand=self.scroll_y.set,
        )
        self.scroll_x.pack(side="bottom", fill="x")
        self.scroll_y.pack(side="right", fill="y")
        self.scroll_x.config(command=self.bookings_table.xview)
        self.scroll_y.config(command=self.bookings_table.yview)

        # Table Headings
        self.bookings_table.heading("booking_id", text="Booking ID")
        self.bookings_table.heading("pickup", text="Pickup Location")
        self.bookings_table.heading("drop", text="Drop Location")
        self.bookings_table.heading("status", text="Status")
        self.bookings_table["show"] = "headings"

        # Column Widths
        self.bookings_table.column("booking_id", width=100, anchor="center")
        self.bookings_table.column("pickup", width=200, anchor="w")
        self.bookings_table.column("drop", width=200, anchor="w")
        self.bookings_table.column("status", width=100, anchor="center")

        self.bookings_table.pack(fill="both", expand=True)

        # Populate the table with bookings
        self.fetch_user_bookings()

        # Back to Dashboard Button
        back_button = tk.Button(
            self.root,
            text="Back to Dashboard",
            bg="#4CAF50",
            fg="white",
            font=("Helvetica", 14),
            width=20,
            relief="flat",
            command=self.back_to_dashboard
        )
        back_button.pack(pady=10)

    def fetch_user_bookings(self):
        """Fetch and display the bookings of the logged-in user."""
        try:
            # Connect to the database
            mydb = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Luffy@98",  # Replace with your MySQL password
                database="taxibookingsystem"
            )
            mycursor = mydb.cursor(dictionary=True)

            # Fetch the user's bookings based on user_id
            query = """
                SELECT b.booking_id, b.from_location, b.to_location, b.status
                FROM bookings b
                WHERE b.user_id = %s
            """
            mycursor.execute(query, (self.user_id,))
            bookings = mycursor.fetchall()

            # Clear the table
            for item in self.bookings_table.get_children():
                self.bookings_table.delete(item)

            # Populate the table
            if bookings:
                for booking in bookings:
                    self.bookings_table.insert(
                        "",
                        "end",
                        values=(
                            booking["booking_id"],
                            booking["from_location"],
                            booking["to_location"],
                            booking["status"]
                        )
                    )
            else:
                messagebox.showinfo("No Bookings", "You have no bookings yet.")

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"An error occurred: {err}")
        finally:
            if 'mydb' in locals():
                mydb.close()

    def back_to_dashboard(self):
        """Close the current window and call the back_to_dashboard callback."""
        self.root.destroy()
        self.back_to_dashboard_callback()
