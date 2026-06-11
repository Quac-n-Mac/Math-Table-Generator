import tkinter as tk
from tkinter.ttk import *

gui = tk.Tk()
gui.config(bg="lightgray")
gui.title("Workout Buddy")


def generate():
    out = ""
    for i in range(1, opts.get()):
        out+=str(nums.get()) + " x " + str(i) + " = " + str(nums.get()*i)+"\n"
        output.config(text=out)


title = tk.Label(gui, text="Mathematical table",background="lightgray", font=("arial",12))

frame = tk.Frame(gui, background="lightgray")


range_text = tk.Label(frame, text="Number and Range:",background="lightgray", font=("arial",12))

nums = tk.IntVar()

dropdown = Combobox(frame, textvariable=nums, width=5)
dropdown["values"]=tuple(range(101))

opts = tk.IntVar()

r1 = tk.Radiobutton(frame, text=10, background="lightgray",variable=opts, value=11, font=("arial",12))
r2 = tk.Radiobutton(frame, text=20, background="lightgray",variable=opts, value=21, font=("arial",12))
r3 = tk.Radiobutton(frame, text=30, background="lightgray",variable=opts, value=31, font=("arial",12))

gen = tk.Button(gui, text="Generate", background="white", command=generate)

output = tk.Label(gui, text="chose", font=("arial",12))

title.pack(pady=10)

frame.pack()

range_text.grid(row=1, column=1)
dropdown.grid(row=1, column=2)

r1.grid(row=1, column=3)
r2.grid(row=2, column=3)
r3.grid(row=3, column=3)

gen.pack()

output.pack(pady=50)

gui.mainloop()