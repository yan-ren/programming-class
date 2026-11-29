'''
pygame calculator

Click the buttons or use the keyboard. Enter means =, Escape means C
This version accepts whole-number input and calculates one operation at a time.
For example: 12 + 3 = Results can be negative or decimal
'''
import pygame

def calculate(first, second, operator):
    if operator == '+':
        return first + second
    elif operator == '-':
        return first - second
    elif operator == '*':
        return first * second
    elif operator == '/':
        if second == 0:
            return 'Error'
        return first / second

pygame.init()
screen = pygame.display.set_mode((360, 500))
pygame.display.set_caption('Calculator')
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
small_font = pygame.font.SysFont(None, 24)

background = (25, 30, 42)
number_color = (61, 71, 90)
operator_color = (45, 111, 180)
clear_color = (165, 65, 75)
white = (245, 247, 250)

layout = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['C', '0', '=', '+'],
]

buttons = []
for row in range(4):
    for column in range(4):
        x = 20 + column * 82
        y = 150 + row * 72
        rect = pygame.Rect(x, y, 74, 68)
        buttons.append((layout[row][column], rect))

display = '0'
first_number = None
operator = ''
second_number = None
new_number = True
result = None

running = True
while running:
    for event in pygame.event.get():
        pressed = ''
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for label, rect in buttons:
                if rect.collidepoint(event.pos):
                    pressed = label
                    break
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                pressed = '='
            elif event.key == pygame.K_ESCAPE:
                pressed = 'C'
            elif event.unicode in "0123456789+-*/=cC":
                pressed = event.unicode.upper()

        # update the calculator's state
        if pressed.isdigit():
            if operator == '':
                if first_number is None:
                    first_number = pressed
                else:
                    first_number += pressed
            else:
                if second_number is None:
                    second_number = pressed
                else:
                    second_number += pressed
        elif pressed == 'C':
            display = ''
            first_number = None
            operator = ''
            second_number = None
        elif pressed in ('+', '-', '*', '/'):
            if display != 'Error' and operator == '' and first_number:
                operator = pressed
        elif pressed == '=' and operator != '':
            result = calculate(float(first_number), float(second_number), operator)
            first_number = None
            operator = ''
            second_number = None

    screen.fill(background)
    title = small_font.render("My Calculator", True, white)
    screen.blit(title, (20, 15))
    pygame.draw.rect(screen, (235, 240, 245), (20, 45, 320, 90))

    if first_number:
        display = str(first_number)
    if operator != '':
        display += operator
    if second_number:
        display += str(second_number)

    text = small_font.render(display, True, number_color)
    screen.blit(text, (30, 53))
    if result:
        text = font.render(str(result), True, background)
    else:
        text = font.render(display, True, background)
    screen.blit(text, text.get_rect(midright=(330, 104)))

    for label, rect in buttons:
        color = number_color
        if label in ("+", "-", "*", "/", "="):
            color = operator_color
        elif label == 'C':
            color = clear_color
        pygame.draw.rect(screen, color, rect, border_radius=8)
        text = font.render(label, True, white)
        screen.blit(text, text.get_rect(center=rect.center))

    hint = small_font.render('Enter = result Esc = clear', True, white)
    screen.blit(hint, (20, 466))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()