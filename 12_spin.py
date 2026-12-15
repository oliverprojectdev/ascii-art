import pygame
import math
from PIL import Image

ramp = "@%#*+=-:. "

original = Image.open("examples/colour.jpg").convert("RGB")
width = 60
aspect = original.height / original.width
height = int(width * aspect * 0.5)

pygame.init()
font = pygame.font.SysFont("Courier New", 14)
char_w, char_h = font.size("@")

pad = 60
screen = pygame.display.set_mode((width * char_w + pad * 2, height * char_h + pad * 2))
pygame.display.set_caption("Spinning ASCII Art")
clock = pygame.time.Clock()

angle = 0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    squash = abs(math.cos(math.radians(angle)))
    current_width = max(1, int(width * squash))
    img = original.resize((current_width, height))
    x_offset = (width - current_width) // 2

    screen.fill((0, 0, 0))
    for y in range(height):
        for x in range(current_width):
            r, g, b = img.getpixel((x, y))
            brightness = (r + g + b) // 3
            index = brightness * (len(ramp) - 1) // 255
            glyph = font.render(ramp[index], True, (r, g, b))
            px = pad + (x + x_offset) * char_w
            py = pad + y * char_h
            screen.blit(glyph, (px, py))
    pygame.display.flip()

    angle = angle + 4
    clock.tick(20)

pygame.quit()