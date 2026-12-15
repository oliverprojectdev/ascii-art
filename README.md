# ASCII art project!

teaching myself Python from scratch by building ASCII art, starting with a single printed flower and ending with a program that turns any image into text art.

## image-to-ASCII converter!

the main project: it reads an image, measures how light or dark each part is, and swaps each patch for a character of matching density.

**input:**

![Source image](examples/input.jpg)

**output:**

![ASCII output](examples/image_output.png)

## how it works!

each pixel's brightness (0–255) maps to a character from a ramp ordered dark → light. dark areas become heavy characters like `@`, light areas become blank space.

## running it!

install Pillow with `pip install pillow`, drop an image named `input.jpg` in the folder, and run `python 08_converter.py`.

## viewing it in a window!

run `09_window.py` to open the ASCII art in its own window instead of the terminal.

## the learning journey!

each file is one step, building the skills the converter needed:

- `01_hello_flower.py`  first printed ASCII art
- `02_variables.py`  storing art in variables
- `03_patterns.py`  loops: triangles, squares, diamonds
- `04_colours.py`  coloured terminal text
- `05_parameters.py`  reusable functions
- `06_lists.py`  lists, indexing, and the brightness ramp
- `07_image_test.py` reading real pixels with Pillow
- `08_converter.py`  the full image-to-ASCII converter
- `09_window.py`  displays the ASCII art in its own window (tkinter)
- `10_window.py`  displays the ASCII art in its own colour within the terminal
- `11_colour_window.py`  coloured ASCII in a window (pygame)
- `12_spin.py`  spinning coloured ASCII animation (pygame)
