import tkinter as tk
from tkinter import ttk
import time
import threading

vehicle_counts = {"Road A": 0, "Road B": 0, "Road C": 0, "Road D": 0}
signal_duration = 5
cycle_time = 3 * signal_duration


def update_vehicle_counts():
    import random
    while True:
        for road in vehicle_counts:
            vehicle_counts[road] += random.randint(0, 5)
        time.sleep(5)


def update_signal_status():
    while True:
        for road in vehicle_counts:
            status_label.config(text=f"Active: {road}")
            for r, frame in road_frames.items():
                frame.config(style=f"{'Green' if r == road else 'Red'}.TFrame")

            for i in range(signal_duration, -1, -1):
                if vehicle_counts[road] == 0:
                    break
                countdown_label.config(text=f"Time: {i}s")
                if vehicle_counts[road] > 0:
                    vehicle_counts[road] -= 1
                time.sleep(1)
            time.sleep(1)


def start_gui():
    while True:
        for road, count in vehicle_counts.items():
            road_labels[road].config(text=f"{road}\n{count} vehicles")
        time.sleep(1)


root = tk.Tk()
root.title("Traffic Management")
root.geometry("600x600")

style = ttk.Style()
style.configure("Green.TFrame", background="green")
style.configure("Red.TFrame", background="red")

main_frame = ttk.Frame(root)
main_frame.place(relx=0.5, rely=0.5, anchor="center")

road_frames = {}
road_labels = {}

# North road
road_frames["Road A"] = ttk.Frame(main_frame, width=100, height=50, style="Red.TFrame")
road_frames["Road A"].grid(row=0, column=1, pady=20)
road_labels["Road A"] = ttk.Label(road_frames["Road A"], text="Road A\n0")
road_labels["Road A"].place(relx=0.5, rely=0.5, anchor="center")

# East road
road_frames["Road B"] = ttk.Frame(main_frame, width=100, height=50, style="Red.TFrame")
road_frames["Road B"].grid(row=1, column=2, padx=20)
road_labels["Road B"] = ttk.Label(road_frames["Road B"], text="Road B\n0")
road_labels["Road B"].place(relx=0.5, rely=0.5, anchor="center")

# South road
road_frames["Road C"] = ttk.Frame(main_frame, width=100, height=50, style="Red.TFrame")
road_frames["Road C"].grid(row=2, column=1, pady=20)
road_labels["Road C"] = ttk.Label(road_frames["Road C"], text="Road C\n0")
road_labels["Road C"].place(relx=0.5, rely=0.5, anchor="center")

# West road
road_frames["Road D"] = ttk.Frame(main_frame, width=100, height=50, style="Red.TFrame")
road_frames["Road D"].grid(row=1, column=0, padx=20)
road_labels["Road D"] = ttk.Label(road_frames["Road D"], text="Road D\n0")
road_labels["Road D"].place(relx=0.5, rely=0.5, anchor="center")

# Center status
status_frame = ttk.Frame(main_frame, width=100, height=100)
status_frame.grid(row=1, column=1)
status_label = ttk.Label(status_frame, text="Initializing...")
status_label.pack(pady=5)
countdown_label = ttk.Label(status_frame, text="Time: --s")
countdown_label.pack(pady=5)

threading.Thread(target=update_vehicle_counts, daemon=True).start()
threading.Thread(target=update_signal_status, daemon=True).start()
threading.Thread(target=start_gui, daemon=True).start()

root.mainloop()