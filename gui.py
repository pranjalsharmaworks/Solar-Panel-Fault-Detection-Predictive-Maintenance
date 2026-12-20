import tkinter as tk
from tkinter import messagebox
import numpy as np
import joblib

# Load Model
model = joblib.load("solar_fault_detection_model.pkl")

# Prediction Function
def predict_fault():
    try:
        voltage = float(entry_voltage.get())
        current = float(entry_current.get())
        power = float(entry_power.get())

        # Order of inputs must match training input order
        input_data = np.array([[voltage, current, power]])
        prediction = model.predict(input_data)

        if prediction[0] == 1:
            messagebox.showerror("Prediction Result", "⚠ Fault Detected — Maintenance Required")
        else:
            messagebox.showinfo("Prediction Result", "✔ Solar Panel Working Properly")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values for all fields.")

# Tkinter GUI
root = tk.Tk()
root.title("Solar Panel Fault Detection System")
root.geometry("420x300")
root.configure(bg="#d7efff")

tk.Label(root, text="Solar Panel Fault Detection", font=("Arial", 16, "bold"), bg="#d7efff").pack(pady=10)

frame = tk.Frame(root, bg="#d7efff")
frame.pack()

# Input fields
tk.Label(frame, text="Voltage:", bg="#d7efff", font=("Arial", 12)).grid(row=0, column=0, pady=5)
entry_voltage = tk.Entry(frame, font=("Arial", 12))
entry_voltage.grid(row=0, column=1)

tk.Label(frame, text="Current:", bg="#d7efff", font=("Arial", 12)).grid(row=1, column=0, pady=5)
entry_current = tk.Entry(frame, font=("Arial", 12))
entry_current.grid(row=1, column=1)

tk.Label(frame, text="Power:", bg="#d7efff", font=("Arial", 12)).grid(row=2, column=0, pady=5)
entry_power = tk.Entry(frame, font=("Arial", 12))
entry_power.grid(row=2, column=1)

# Predict button
predict_button = tk.Button(root, text="Predict", command=predict_fault, bg="#007acc", fg="white", font=("Arial", 13, "bold"))
predict_button.pack(pady=20)

root.mainloop()
