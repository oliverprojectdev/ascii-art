import tkinter as tk
from PIL import Image

ramp = "@%#*+=-:. "

img = Image.open("examples/input.jpg").convert("L")
width = 80
aspect = img.height / img.width
height = int(width * aspect * 0.5)
img = img.resize((width, height))

art = ""
for y in range(height):
    line = ""
    for x in range(width):
        brightness = img.getpixel((x, y))
        index = brightness * (len(ramp) - 1) // 255
        line += ramp[index]
    art += line + "\n"

window = tk.Tk()
window.title("ASCII Art")
window.configure(bg="black")

label = tk.Label(window, text=art, font=("Courier New", 6), fg="white", bg="black", justify="left")
label.pack(padx=10, pady=10)

window.mainloop()
