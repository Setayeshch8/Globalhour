import tkinter as tk
from tkinter import ttk
from datetime import datetime
import pytz

class WorldClockApp:
    def __init__(self, root):
        """
        Initialize the World Clock application UI and logic.
        """
        self.root = root
        self.root.title("World Clock")
        self.root.geometry("450x250")
        self.root.resizable(False, False)
        self.root.configure(bg="#2c3e50")  # Dark blue background

        # Dictionary of timezones with friendly city names including Iran and more
        self.timezones = {
            "New York (US/Eastern)": "US/Eastern",
            "Los Angeles (US/Pacific)": "US/Pacific",
            "London (Europe/London)": "Europe/London",
            "Paris (Europe/Paris)": "Europe/Paris",
            "Moscow (Europe/Moscow)": "Europe/Moscow",
            "Dubai (Asia/Dubai)": "Asia/Dubai",
            "Beijing (Asia/Shanghai)": "Asia/Shanghai",
            "Tokyo (Asia/Tokyo)": "Asia/Tokyo",
            "Sydney (Australia/Sydney)": "Australia/Sydney",
            "Mumbai (Asia/Kolkata)": "Asia/Kolkata",
            "Tehran (Asia/Tehran)": "Asia/Tehran",
            "Sao Paulo (America/Sao_Paulo)": "America/Sao_Paulo",
            "Johannesburg (Africa/Johannesburg)": "Africa/Johannesburg",
            "Berlin (Europe/Berlin)": "Europe/Berlin",
            "Singapore (Asia/Singapore)": "Asia/Singapore",
        }

        self.selected_timezone = tk.StringVar()
        self.selected_timezone.set("New York (US/Eastern)")

        self.create_widgets()
        self.update_time()

    def create_widgets(self):
        """
        Create and place the UI widgets.
        """
        # Style configuration for ttk widgets
        style = ttk.Style(self.root)
        style.theme_use('clam')
        style.configure("TCombobox",
                        fieldbackground="#34495e",
                        background="#34495e",
                        foreground="white",
                        font=("Segoe UI", 12))
        style.map('TCombobox',
                  fieldbackground=[('readonly', '#34495e')],
                  background=[('readonly', '#34495e')])

        # Label for instruction
        label = tk.Label(self.root, text="Select Timezone:", font=("Segoe UI", 14, "bold"),
                         bg="#2c3e50", fg="white")
        label.pack(pady=(25, 10))

        # Dropdown (Combobox) for timezone selection
        self.timezone_combo = ttk.Combobox(self.root, textvariable=self.selected_timezone,
                                           values=list(self.timezones.keys()), state="readonly",
                                           font=("Segoe UI", 12), width=35)
        self.timezone_combo.pack(pady=5)
        self.timezone_combo.bind("<<ComboboxSelected>>", lambda e: self.update_time())

        # Label to display the current time in selected timezone
        self.time_label = tk.Label(self.root, text="", font=("Segoe UI", 36, "bold"),
                                   bg="#2c3e50", fg="#ecf0f1")
        self.time_label.pack(pady=20)

        # Update button with hover effect
        self.update_btn = tk.Button(self.root, text="Update Time", font=("Segoe UI", 12, "bold"),
                                    command=self.update_time, bg="#2980b9", fg="white",
                                    activebackground="#3498db", activeforeground="white",
                                    relief=tk.FLAT, padx=15, pady=8, cursor="hand2")
        self.update_btn.pack()

        # Hover effect for button
        self.update_btn.bind("<Enter>", lambda e: self.update_btn.config(bg="#3498db"))
        self.update_btn.bind("<Leave>", lambda e: self.update_btn.config(bg="#2980b9"))

    def update_time(self):
        """
        Update the displayed time according to the selected timezone.
        """
        tz_name = self.timezones[self.selected_timezone.get()]
        timezone = pytz.timezone(tz_name)
        now = datetime.now(timezone)
        # Format time in 24-hour format HH:MM:SS
        time_str = now.strftime("%H:%M:%S")
        self.time_label.config(text=time_str)
        # Schedule next update after 1 second
        self.root.after(1000, self.update_time)

def main():
    root = tk.Tk()
    app = WorldClockApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()