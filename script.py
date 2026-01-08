from tkinter import *

# 1. SETUP: Create the window and the screen
root = Tk()
root.title("Mubeen the don's calculator")

screen = Entry(root)
screen.grid(row=0, column=0, columnspan=4)

# 2. LOGIC: What happens when you click?
def press(key):
    if key == "=":
        result = eval(screen.get())
        screen.delete(0, END)
        screen.insert(END, result)
    elif key == "C":
        screen.delete(0, END)
    else:
        screen.insert(END, key)

# 3. BUTTONS: Use a list and a loop to build the calculator
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]

r = 1
c = 0

for b in buttons:
    # This is the simple way to make a button in a loop
    Button(root, text=b, width=5, command=lambda x=b: press(x)).grid(row=r, column=c)
    c += 1
    if c > 3: # Move to the next row after 4 buttons
        c = 0
        r += 1

root.mainloop()