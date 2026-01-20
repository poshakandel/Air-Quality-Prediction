
import tkinter as tk
from tkinter import messagebox

# AQI to Air Quality Logic

def predict_air_quality():
    try:
        aqi = float(entry_aqi.get())

        if aqi <= 50:
            result = "Good"
        elif aqi <= 100:
            result = "Moderate"
        else:
            result = "Poor"

        label_result.config(
            text=f"Predicted Air Quality: {result}",
            fg="green" if result == "Good" else "orange" if result == "Moderate" else "red"
        )

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid AQI number")


# Tkinter Window
window = tk.Tk()
window.title("Air Quality Level Prediction")
window.geometry("400x300")
window.resizable(False, False)


# UI Components
title = tk.Label(
    window,
    text="Air Quality Prediction System",
    font=("Arial", 14, "bold")
)
title.pack(pady=15)

label_aqi = tk.Label(window, text="Enter AQI Value:")
label_aqi.pack()

entry_aqi = tk.Entry(window, width=20)
entry_aqi.pack(pady=5)

btn_predict = tk.Button(
    window,
    text="Predict Air Quality",
    command=predict_air_quality,
    bg="#4CAF50",
    fg="white",
    width=20
)
btn_predict.pack(pady=15)

label_result = tk.Label(
    window,
    text="Predicted Air Quality: ",
    font=("Arial", 12)
)
label_result.pack(pady=10)


# Run Application
window.mainloop()
