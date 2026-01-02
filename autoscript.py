import os
import tkinter as tk
from tkinter import messagebox

# Get common user directories
desktop_path = os.path.join(os.environ["USERPROFILE"], "Desktop")
documents_path = os.path.join(os.environ["USERPROFILE"], "Documents")
downloads_path = os.path.join(os.environ["USERPROFILE"], "Downloads")

locations = {
    "Desktop": desktop_path,
    "Documents": documents_path,
    "Downloads": downloads_path
}

def create_item():
    choice = option_var.get()        # File or Folder
    location = location_var.get()    # Selected location
    name = name_entry.get().strip()  # Name entered by user

    if not name:
        messagebox.showerror("Error", "Please enter a name!")
        return

    target_path = os.path.join(locations[location], name)

    try:
        if choice == "File":
            with open(target_path, "w") as f:
                f.write("This is an auto-created file.\n")
            messagebox.showinfo("Success", f"File created at:\n{target_path}")
        else:  # Folder
            os.makedirs(target_path, exist_ok=True)
            messagebox.showinfo("Success", f"Folder created at:\n{target_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Could not create {choice.lower()}:\n{e}")

# Tkinter GUI setup
root = tk.Tk()
root.title("File/Folder Creator")

# Option: File or Folder
option_var = tk.StringVar(value="File")
tk.Label(root, text="Choose what to create:").pack(pady=5)
tk.Radiobutton(root, text="File", variable=option_var, value="File").pack()
tk.Radiobutton(root, text="Folder", variable=option_var, value="Folder").pack()

# Location dropdown
location_var = tk.StringVar(value="Desktop")
tk.Label(root, text="Choose location:").pack(pady=5)
location_menu = tk.OptionMenu(root, location_var, *locations.keys())
location_menu.pack()

# Name entry
tk.Label(root, text="Enter name:").pack(pady=5)
name_entry = tk.Entry(root, width=30)
name_entry.pack()

# Create button
tk.Button(root, text="Create", command=create_item).pack(pady=10)

root.mainloop()
