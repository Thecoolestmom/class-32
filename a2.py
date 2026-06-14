# 1) Import everything from `tkinter` to build the GUI.
import tkinter as tk
root = tk.Tk()
root.title("Login App")
root.geometry("400x400")
frame = tk.Frame(root, height=400, width=400, bg="lightgray")
frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
name_lbl = tk.Label(frame, text="Full Name:", bg="lightgray", fg="black", width=15)
email_lbl = tk.Label(frame, text="Email Id:", bg="lightgray", fg="black", width=15)
pass_lbl = tk.Label(frame, text="Password:", bg="lightgray", fg="black", width=15)
name_entry = tk.Entry(frame)
email_entry = tk.Entry(frame)
pass_entry = tk.Entry(frame, show="*")
def display():
    global message
    username = name_entry.get()
    greeting = f"Hello, {username}!"
    message = f"{greeting}\nYour account has been created successfully!"
    textbox.insert(tk.END, message)
textbox = tk.Text(root, height=10, width=50)
btn = tk.Button(frame, text="Create Account", command=display, bg="blue", fg="white")
name_lbl.place(x=20, y=20)
email_lbl.place(x=20, y=50)
pass_lbl.place(x=20, y=80)
name_entry.place(x=180, y=20)
email_entry.place(x=180, y=50)
pass_entry.place(x=180, y=80)
btn.place(x=100, y=120)
textbox.place(x=50, y=160)
root.mainloop()
# 2) Create the main window using `root = Tk()`.

# 3) Set window properties:
#    a) Set the title to "Login App".
#    b) Set the window size to 400x400.

# 4) Create a `Frame` widget to organize the form elements:
#    a) Attach the frame to `root`.
#    b) Set height, width, and background color.

# 5) Create three labels inside the frame:
#    a) Label for Full Name.
#    b) Label for Email Id.
#    c) Label for Password.
#    (Set background color, text color, and width for each label.)

# 6) Create Entry widgets inside the frame for user input:
#    a) `name_entry` for full name input.
#    b) `email_entry` for email input.
#    c) `pass_entry` for password input with hidden characters using `show="*"`.

# 7) Define a function `display()` that runs when the button is clicked:
#    a) Get the entered name using `name_entry.get()`.
#    b) Create a greeting message using the name.
#    c) Create a confirmation message for account creation.
#    d) Insert the greeting and message into the `textbox` using `textbox.insert(...)`.

# 8) Create a `Text` widget named `textbox` to display output messages.

# 9) Create a Button widget `btn`:
#    a) Set text to "Create Account".
#    b) Set `command=display` so clicking the button calls the `display()` function.
#    c) Set the button background color.

# 10) Arrange all widgets using `place()`:
#     a) Place the frame on the window.
#     b) Place each label and its corresponding entry box.
#     c) Place the button below the input fields.
#     d) Place the textbox at the bottom to show messages.

# 11) Start the GUI event loop using `root.mainloop()`
#     so the window stays open and responds to user actions.