from tkinter import *

def calculate_on_click():
    miles = float(miles_input.get())
    km = round(miles * 1.60934, 2)
    convert_to_km.config(text=f"{km}")

window = Tk()
window.title("Mile to Km Converter")
window.config(padx=30, pady=30)

# Entry
miles_input = Entry(width=7)
miles_input.insert(END, string=0)
miles_input.grid(column=1, row=0)

# Labels
mile = Label(window, text="Mile")
mile.grid(column=2, row=0)

equal_to = Label(window, text="is equal to")
equal_to.grid(column=0, row=1)

convert_to_km = Label(window, text="0")
convert_to_km.grid(column=1, row=1)

km = Label(window, text="Km")
km.grid(column=2, row=1)

# Button
calculate_button = Button(window, text="Calculate", command=calculate_on_click)
calculate_button.grid(column=1, row=2)

window.mainloop()