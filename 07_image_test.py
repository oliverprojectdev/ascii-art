from PIL import Image 
img = Image.open("input.jpg")
img = img.convert("L")

print(img.size)
print(img.getpixel((0, 0)))

