from PIL import Image

ramp = "@%#*+=-:. "

img = Image.open("examples/input.jpg")
img = img.convert("L")

width = 80
aspect = img.height / img.width
height = int(width * aspect * 0.5)
img = img.resize((width, height))

for y in range(height):
    line = ""
    for x in range(width):
        brightness = img.getpixel((x, y))
        index = brightness * (len(ramp) - 1) // 255
        line = line + ramp[index]
    print(line)
