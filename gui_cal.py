import tkinter as tk

# create the main window 
root = tk.Tk()
# set the title of the window
root.title("calculator GUI")
# set the size of the window
root.geometry("300x400")
entry = tk.Entry(root, width=16 , borderwidth=5, font=('Arial', 18), relief = "solid")
entry.grid(row=0,column=0, columnspan=4)
# function when a button is clicked
def click(number):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, str(current) + str(number))

# clean screen 
def clear():
    entry.delete(0, tk.END)

# calculate the result    
def equal():
    
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
   

# buttons layout 
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('C',4,1), ('=',4,2), ('+',4,3),
]

# create buttons and place them in the grid
for (text, row , col) in buttons:
    if text == 'C':
        action = clear
    elif text == '=':
        action = equal
    else:
        action = lambda x=text: click(x)
    tk.Button(root, text=text, width=10, height=3, command=action , font=('Arial', 18)).grid(row=row, column=col)
# start the main loop
root.mainloop()