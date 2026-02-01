import tkinter as tk
from tkinter import messagebox
from tkcalendar import Calendar
import datetime

class CalendarReminderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Monthly Calendar with Reminders")
        self.events = {}  

      
        self.cal = Calendar(root, selectmode='day')
        self.cal.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

     
        tk.Label(root, text="Date (YYYY-MM-DD):").grid(row=1, column=0, sticky='e')
        self.date_entry = tk.Entry(root)
        self.date_entry.grid(row=1, column=1)

        tk.Label(root, text="Time (HH:MM):").grid(row=2, column=0, sticky='e')
        self.time_entry = tk.Entry(root)
        self.time_entry.grid(row=2, column=1)

        tk.Label(root, text="Reminder:").grid(row=3, column=0, sticky='e')
        self.desc_entry = tk.Entry(root)
        self.desc_entry.grid(row=3, column=1)

      
        tk.Button(root, text="Add Reminder", command=self.add_reminder).grid(row=4, column=0, pady=10)
        tk.Button(root, text="Delete Reminder", command=self.delete_reminder).grid(row=4, column=1, pady=10)
        tk.Button(root, text="View Reminders", command=self.view_reminders).grid(row=4, column=2, pady=10)

    def add_reminder(self):
        date = self.date_entry.get()
        time = self.time_entry.get()
        desc = self.desc_entry.get()
        if not date or not time or not desc:
            messagebox.showwarning("Input Error", "All fields are required.")
            return
        try:
            datetime.datetime.strptime(date, '%Y-%m-%d')
            datetime.datetime.strptime(time, '%H:%M')
        except ValueError:
            messagebox.showwarning("Input Error", "Date or time format is incorrect.")
            return
        self.events[(date, time)] = desc
        messagebox.showinfo("Success", f"Reminder added for {date} at {time}.")
        self.clear_entries()

    def delete_reminder(self):
        date = self.date_entry.get()
        time = self.time_entry.get()
        if not date or not time:
            messagebox.showwarning("Input Error", "Date and time are required to delete a reminder.")
            return
        key = (date, time)
        if key in self.events:
            del self.events[key]
            messagebox.showinfo("Deleted", f"Reminder on {date} at {time} deleted.")
        else:
            messagebox.showwarning("Not Found", "No reminder found for that date and time.")
        self.clear_entries()

    def view_reminders(self):
        if not self.events:
            messagebox.showinfo("Reminders", "No reminders set.")
            return
        reminders = ""
        for (date, time), desc in sorted(self.events.items()):
            reminders += f"{date} {time}: {desc}\n"
        messagebox.showinfo("All Reminders", reminders)

    def clear_entries(self):
        self.date_entry.delete(0, tk.END)
        self.time_entry.delete(0, tk.END)
        self.desc_entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalendarReminderApp(root)
    root.mainloop()
