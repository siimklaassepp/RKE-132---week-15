import tkinter as tk

root = tk.Tk()
root.title("Greeting")
root.geometry("500x300")
root.grid_columnconfigure(0, weight=1)

def say_hello():
    greeting_Label.config(text="Hello world!")
def greet_user():
    name = name_input.get()
    greeting_Label.config(text=f" Hello {name}!")


greeting_Label = tk.Label(root, text="nothing to see here yet")
greeting_Label.grid(row=0,column=0, pady=10)

hello_Button = tk.Button(root, text="Click me", command=say_hello)
hello_Button.grid(row=1, column=0,pady=10)

name_input = tk.Entry(root, width=30)
name_input.grid(row=2,column=0,pady=10)

greet_button = tk.Button(root, text="Greet me", command=greet_user)
greet_button.grid(row=3,column=0,pady=10)


root.mainloop()
