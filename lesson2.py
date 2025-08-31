import tkinter as tk

# Create main window
root = tk.Tk()
root.title("On-screen Keyboard")
root.geometry("950x270")

# Entry widget for input
entry = tk.Entry(root, width=60, font=('Arial', 16))
entry.grid(row=0, column=0, columnspan=19, padx=10, pady=10)

# Function to handle key press
def press(key):
    if key == "Space":
        entry.insert(tk.END, " ")
    elif key == "Back":
        entry.delete(len(entry.get()) - 1, tk.END)
    elif key == "Enter":
        print("Sovan :", entry.get())
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, key)

# Define keyboard layout
keys = [
    ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
    ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'],
    ['Z', 'X', 'C', 'V', 'B', 'N', 'M'],
    ['Space', 'Back', 'Enter']
]

# Create buttons
for r, row in enumerate(keys, 1):
    for c, key in enumerate(row):
        width = 7 if key not in ['Space', 'Back', 'Enter'] else 12
        btn = tk.Button(root, text=key, width=width, height=2, font=('Arial', 12),
                        command=lambda k=key: press(k))
        btn.grid(row=r, column=c, padx=3, pady=3)

# Start the main event loop
root.mainloop()
