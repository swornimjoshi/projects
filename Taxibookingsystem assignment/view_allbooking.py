import tkinter as tk
from tkinter import ttk
import mysql.connector
from tkinter import messagebox


class ViewBookingsGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("View Bookings")
        self.root.geometry("800x500")
        self.root.configure(bg="#f5f5f5")

        # Database setup
        self.setup_database()

        # Header Label
        header_label = tk.Label(
            self.root,
            text="Booking Records",
            bg="#4CAF50",
            fg="white",
            font=("Helvetica", 18, "bold"),
            pady=10
        )
        header_label.pack(fill="x")

        # Treeview Frame
        tree_frame = tk.Frame(self.root, bg="#ffffff", padx=10, pady=10)
        tree_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Treeview for displaying bookings
        self.booking_tree = ttk.Treeview(tree_frame, columns=(
            "booking_id", "user_id", "driver_id", "from_location", "to_location",
            "booking_date", "booking_time", "payment_type", "status", "created_at"
        ), show="headings", height=20)

        # Define columns
        for col in self.booking_tree["columns"]:
            self.booking_tree.heading(col, text=col.replace("_", " ").title())
            self.booking_tree.column(col, anchor="center", width=100)

        # Attach the Treeview to a vertical scrollbar
        scroll_y = tk.Scrollbar(tree_frame, orient="vertical", command=self.booking_tree.yview)
        self.booking_tree.configure(yscroll=scroll_y.set)
        scroll_y.pack(side="right", fill="y")
        self.booking_tree.pack(fill="both", expand=True)

        # Back Button
        back_button = tk.Button(
            self.root,
            text="Back to Dashboard",
            bg="#f44336",
            fg="white",
            font=("Helvetica", 12),
            width=20,
            relief="flat",
            command=self.back_to_dashboard
        )
        back_button.pack(pady=10)

        # Load Data into Treeview
        self.load_bookings()

    def setup_database(self):
        """Sets up the MySQL database connection."""
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Luffy@98",
            database="taxibookingsystem"
        )
        self.cursor = self.conn.cursor()

    def load_bookings(self):
        """Loads bookings from the database into the Treeview."""
        try:
            self.cursor.execute("SELECT * FROM Bookings")
            rows = self.cursor.fetchall()

            # Clear existing rows in Treeview
            for item in self.booking_tree.get_children():
                self.booking_tree.delete(item)

            # Insert rows into Treeview
            for row in rows:
                self.booking_tree.insert("", "end", values=row)

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error fetching bookings: {err}")

    def back_to_dashboard(self):
        """Handles the back-to-dashboard action."""
        self.cursor.close()
        self.conn.close()
        self.root.destroy()
        print("Returning to the main dashboard...")  # Placeholder for actual navigation logic


# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    app = ViewBookingsGUI(root)
    root.mainloop()
