import tkinter as tk
from tkinter import messagebox

def on_click(button_text):
    """Function for on-screen button clicks."""
    current_text = entry.get()
    
    if button_text == "=":
        try:
            result = eval(current_text)
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
        except:
            messagebox.showerror("Error", "Invalid Input")
            entry.delete(0, tk.END)
    elif button_text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, button_text)

def key_input(event):
    """Function to handle physical keyboard presses."""
    key = event.char
    # If the key is a number or operator, add it to display
    if key in "0123456789+-*/.":
        entry.insert(tk.END, key)
    # If the key is Enter, calculate
    elif event.keysym == "Return":
        on_click("=")
    # If the key is Escape, clear
    elif event.keysym == "Escape":
        on_click("C")
    # If the key is Backspace, delete the last character
    elif event.keysym == "BackSpace":
        current = entry.get()
        entry.delete(0, tk.END)
        entry.insert(tk.END, current[:-1])

# --- GUI Setup ---
root = tk.Tk()
root.title("Keyboard Calculator")

# The 'entry' is where text appears
entry = tk.Entry(root, font=("Arial", 24), borderwidth=5, justify='right')
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# --- THE KEYBOARD LINK ---
# This binds any key press to the 'key_input' function
root.bind("<Key>", key_input)

# Create the visual buttons
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]

row_val, col_val = 1, 0
for button in buttons:
    action = lambda x=button: on_click(x)
    tk.Button(root, text=button, width=5, height=2, font=("Arial", 14),
              command=action).grid(row=row_val, column=col_val, padx=2, pady=2)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

root.mainloop()

