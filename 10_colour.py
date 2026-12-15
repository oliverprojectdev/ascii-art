import tkinter as tk
from PIL import Image

ramp = "@%#*+=-:. "

img = Image.open("examples/colour.jpg").convert("RGB")
width = 80
aspect = img.height / img.width
height = int(width * aspect * 0.5)
img = img.resize((width, height))

reset = "\033[0m"

for y in range(height):
    line = ""
    for x in range(width):
        r, g, b = img.getpixel((x, y))
        brightness = (r + g + b) // 3
        index = brightness * (len(ramp) - 1) // 255
        colour = "\033[38;2;" + str(r) + ";" + str(g) + ";" + str(b) + "m"
        line = line + colour + ramp[index]
    print(line + reset)

window = tk.Tk()
window.title("ASCII Art")
window.configure(bg="black")

label = tk.Label(window, text=art, font=("Courier New", 6), fg="white", bg="black", justify="left")
label.pack(padx=10, pady=10)

window.mainloop()