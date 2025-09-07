import tkinter as tk
from tkinter import ttk
import time
import threading

# Initial vehicle counts for roads
vehicle_counts = {"Road A": 0, "Road B": 0, "Road C": 0, "Road D": 0}
signal_duration = 5  # Green signal duration in seconds
cycle_time = 3 * signal_duration  # Red signal wait time in seconds

def update_vehicle_counts():
    """
    Simulates dynamic vehicle count changes (dummy data).
    Replace this with real detection logic.
    """
    import random
    while True:
        for road in vehicle_counts:
            vehicle_counts[road] += random.randint(0, 5)  # Increment randomly
        time.sleep(5)  # Update every 5 seconds

def update_signal_status():
    while True:
        for road in vehicle_counts:
            status_label.config(text=f"Green Signal: {road}")
            for r, label in road_labels.items():
                color = "green" if r == road else "red"
                label.config(background=color)
k
            # Allow green signal for the specified duration
            for i in range(signal_duration, -1, -1):
                if vehicle_counts[road]==0:
                    break
                countdown_label.config(text=f"Time Remaining: {i}s")
                if vehicle_counts[road] >0:
                    vehicle_counts[road]-=1
                time.sleep(1)

            # Pause for 3 cycles (other roads)
            time.sleep(1)

def start_gui():
    """
    Updates the GUI with live vehicle counts.
    """
    while True:
        for road, count in vehicle_counts.items():
            road_labels[road].config(text=f"{road}: {count} vehicles")
        time.sleep(1)

# GUI setup
root = tk.Tk()
root.title("Smart Traffic Management")
root.geometry("400x300")

# Title
title_label = ttk.Label(root, text="Traffic Signal Management", font=("Arial", 16))
title_label.pack(pady=10)

# Road information labels
road_labels = {}
for road in vehicle_counts:
    label = ttk.Label(root, text=f"{road}: 0 vehicles", font=("Arial", 14))
    label.pack(pady=5)
    road_labels[road] = label

# Signal status and countdown
status_label = ttk.Label(root, text="Initializing...", font=("Arial", 14), foreground="blue")
status_label.pack(pady=10)
countdown_label = ttk.Label(root, text="Time Remaining: --s", font=("Arial", 14), foreground="green")
countdown_label.pack(pady=5)

# Start threads for vehicle count updates and signal control
threading.Thread(target=update_vehicle_counts, daemon=True).start()
threading.Thread(target=update_signal_status, daemon=True).start()
threading.Thread(target=start_gui, daemon=True).start()

# Start GUI loop
root.mainloop()
