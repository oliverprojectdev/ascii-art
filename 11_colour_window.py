import pygame
from PIL import Image

ramp = "@%#*+=-:. "

img = Image.open("examples/colour.jpg").convert("RGB")
width = 60
aspect = img.height / img.width
height = int(width * aspect * 0.5)
img = img.resize((width, height))

pygame.init()
front = pygame.font.SysFont("Courier New", 14)
char_w, char_h = front.size("@")

pad = 60
screen = pygame.display.set_mode((width * char_w + pad * 2, height * char_h + pad * 2))
pygame.display.set_caption("Colour ASCII Art")
screen.fill((0, 0, 0))

for y in range(height):
    for x in range(width):
        r, g, b = img.getpixel((x, y))
        brightness = (r + g + b) // 3
        index = brightness * (len(ramp) - 1) // 255
        glyph = front.render(ramp[index], True, (r, g, b))
        screen.blit(glyph, (pad + x * char_w, pad + y * char_h))

pygame.display.flip()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()

