import tkinter as tk
import csv

# Create the main application window
window = tk.Tk()
window.title("Task 3.2 - Save Input to File")
window.geometry("400x300")
window.resizable(False, False)

# Full Name
tk.Label(window, text="Full Name:", font=("Arial", 12)).pack(pady=5)
name_entry = tk.Entry(window, width=30, font=("Arial", 12))
name_entry.pack()

# Email
tk.Label(window, text="Email:", font=("Arial", 12)).pack(pady=5)
email_entry = tk.Entry(window, width=30, font=("Arial", 12))
email_entry.pack()

# Submit Button Function
def save_to_file():
    name = name_entry.get()
    email = email_entry.get()
    if not name or not email:
        result_label.config(text="Please fill in all fields.", fg="red")
        return

    # Save to CSV file
    with open("user_data.csv", "a") as file:
        writer= csv.writer(file)
        writer.writerow([name, email])
        file.write(f"Name: {name}, Email: {email}\n")
    result_label.config(text="Data saved successfully!", fg="green")
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

#Submit Button
tk.Button(window, text="Submit", command=save_to_file, font=("Arial", 12)).pack(pady=10)

#Result label
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack(pady=10)

window.mainloop()


