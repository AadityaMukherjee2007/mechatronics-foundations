import pygame

pygame.init()
screen = pygame.display.set_mode((500, 300))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)          # create fonts ONCE, outside the loop

volume = 50
typing = False
typed = ""

minus_btn = pygame.Rect(40, 120, 40, 40)
plus_btn = pygame.Rect(200, 120, 40, 40)
input_box = pygame.Rect(40, 200, 200, 40)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # 1. Keyboard: arrow keys
        elif event.type == pygame.KEYDOWN and not typing:
            if event.key == pygame.K_UP:
                volume += 5
            elif event.key == pygame.K_DOWN:
                volume -= 5

        # 2. Mouse: one click = one event (unlike mouse.get_pressed, which fires every frame)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if minus_btn.collidepoint(event.pos):
                volume -= 5
            elif plus_btn.collidepoint(event.pos):
                volume += 5
            typing = input_box.collidepoint(event.pos)   # click the box to start typing

        # 3. Typing a value
        elif event.type == pygame.TEXTINPUT and typing:
            if event.text.isdigit():
                typed += event.text
        elif event.type == pygame.KEYDOWN and typing:
            if event.key == pygame.K_BACKSPACE:
                typed = typed[:-1]
            elif event.key == pygame.K_RETURN:
                if typed:
                    volume = int(typed)
                typed = ""
                typing = False

    volume = max(0, min(100, volume))          # always clamp user input

    screen.fill((30, 31, 34))

    label = font.render(f"Volume: {volume}", True, (220, 220, 220))
    screen.blit(label, (40, 60))

    pygame.draw.rect(screen, (80, 80, 90), minus_btn)
    pygame.draw.rect(screen, (80, 80, 90), plus_btn)
    screen.blit(font.render("-", True, (255, 255, 255)), (54, 127))
    screen.blit(font.render("+", True, (255, 255, 255)), (212, 127))

    box_color = (120, 160, 255) if typing else (90, 90, 100)
    pygame.draw.rect(screen, box_color, input_box, 2)
    screen.blit(font.render(typed or "type + Enter", True, (180, 180, 180)), (input_box.x + 8, input_box.y + 8))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
