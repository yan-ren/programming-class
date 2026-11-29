"""Pygame calculator with Heron's formula: enter 2#3#4=.

Use the keyboard or click the buttons. $ followed by = calculates
the square root of the displayed number. C or Escape clears everything.
"""

import math
import pygame


def calculate(first, second, operator):
    if operator == "+":
        return first + second
    elif operator == "-":
        return first - second
    elif operator == "*":
        return first * second
    elif operator == "/":
        if second == 0:
            return "Error"
        return first / second
    elif operator == "$":
        if first < 0:
            return "Error"
        return math.sqrt(first)


def heron(a, b, c):
    # All three sides must be positive and form a triangle.
    if a <= 0 or b <= 0 or c <= 0:
        return "Error"
    if a + b <= c or a + c <= b or b + c <= a:
        return "Error"

    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def main():
    pygame.init()
    screen = pygame.display.set_mode((460, 490))
    pygame.display.set_caption("Calculator - Heron's formula")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    small_font = pygame.font.Font(None, 24)

    background = (25, 30, 42)
    number_color = (61, 71, 90)
    operator_color = (45, 111, 180)
    clear_color = (165, 65, 75)
    white = (245, 247, 250)

    layout = [
        ["7", "8", "9", "/", "#"],
        ["4", "5", "6", "*", " "],
        ["1", "2", "3", "-", " "],
        ["C", "0", "=", "+", "$"],
    ]

    buttons = []
    for row in range(4):
        for column in range(5):
            x = 20 + column * 82
            y = 150 + row * 78
            rect = pygame.Rect(x, y, 74, 68)
            buttons.append((layout[row][column], rect))

    display = "0"
    first_number = None
    operator = ""
    new_number = True  # The next digit replaces the display.
    heron_sides = []  # Stores the first two sides entered with #.

    running = True
    while running:
        for event in pygame.event.get():
            pressed = ""

            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for label, rect in buttons:
                    if rect.collidepoint(event.pos):
                        pressed = label
                        break
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    pressed = "="
                elif event.key == pygame.K_ESCAPE:
                    pressed = "C"
                elif event.unicode in "0123456789+-*/=cC$#":
                    pressed = event.unicode.upper()

            # Update the calculator state.
            if pressed.isdigit():
                if new_number or display == "0":
                    display = pressed
                    new_number = False
                elif len(display) < 12:
                    display += pressed

            elif pressed == "C":
                display = "0"
                first_number = None
                operator = ""
                new_number = True
                heron_sides = []

            elif pressed == "#":
                # A displayed result can also become the first side.
                if display != "Error" and operator == "":
                    heron_sides = [float(display)]
                    operator = "#"
                    new_number = True
                elif operator == "#" and not new_number:
                    if len(heron_sides) == 1:
                        heron_sides.append(float(display))
                        new_number = True
                    else:
                        # A third # would request a fourth side.
                        display = "Error"
                        first_number = None
                        operator = ""
                        new_number = True
                        heron_sides = []

            elif pressed in ("+", "-", "*", "/", "$"):
                if display != "Error" and operator != "#":
                    # Before the second number, another operator replaces it.
                    # After the second number, press = before a new operation.
                    if operator == "" or new_number:
                        first_number = float(display)
                        operator = pressed
                        new_number = True

            elif pressed == "=":
                result = None

                if operator == "#":
                    if len(heron_sides) == 2 and not new_number:
                        a = heron_sides[0]
                        b = heron_sides[1]
                        c = float(display)
                        result = heron(a, b, c)
                    else:
                        result = "Error"  # Three sides are required.
                elif (operator != "" and not new_number) or operator == "$":
                    result = calculate(first_number, float(display), operator)

                if result is not None:
                    if result == "Error":
                        display = "Error"
                    else:
                        display = format(result, ".10g")
                    first_number = None
                    operator = ""
                    new_number = True
                    heron_sides = []

        screen.fill(background)
        title = small_font.render("MY CALCULATOR", True, white)
        screen.blit(title, (20, 15))
        example = small_font.render("Heron: 2#3#4=", True, white)
        screen.blit(example, (280, 15))

        pygame.draw.rect(screen, (235, 240, 245), (20, 45, 420, 90))
        if operator == "#":
            pending = " # ".join(format(side, ".10g") for side in heron_sides)
            pending += " #"
            text = small_font.render(pending, True, number_color)
            screen.blit(text, (30, 53))
        elif operator != "":
            pending = format(first_number, ".10g") + " " + operator
            text = small_font.render(pending, True, number_color)
            screen.blit(text, (30, 53))

        text = font.render(display, True, background)
        screen.blit(text, text.get_rect(midright=(430, 104)))

        for label, rect in buttons:
            color = number_color
            if label in ("+", "-", "*", "/", "=", "$", "#"):
                color = operator_color
            elif label == "C":
                color = clear_color
            pygame.draw.rect(screen, color, rect, border_radius=8)
            text = font.render(label, True, white)
            screen.blit(text, text.get_rect(center=rect.center))

        hint = small_font.render("Enter = result    Esc = clear", True, white)
        screen.blit(hint, (20, 466))
        pygame.display.flip()
        clock.tick(30)

    pygame.quit()


if __name__ == "__main__":
    main()
