import math
import pygame

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 500
BASE = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT - 25) 
SCALE = 500

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 24) 
font_param = pygame.font.SysFont(None, 20) 

pri_color = (220, 220, 220)

x, y = 20, [20, 45, 70, 95, 120, 145]
labels = ["L1", "L2", "M1", "M2", "Mp", "MAX_SPEED"]
inputs = [pygame.Rect(x + 40, y - 2, 40, 20) for y in y]
inputs[-1] = pygame.Rect(x + 120, y[-1] - 2, 40, 20)

params = {
    "L1": 0.36,
    "L2": 0.30,
    "M1": 0.50,
    "M2": 0.40,
    "Mp": 0.20,
    "MAX_SPEED": 1.9
}

A1, A2 = math.radians(45), math.radians(45)

# mathematical functions

def compute_D(target, L1, L2):
    D = (target[0]**2 + target[1]**2 - L1**2 - L2**2) / (2 * L1 * L2)
    return D

def compute_theta_2(D):
    D = max(-1, min(1, D))
    return (math.atan2(math.sqrt(1 - D**2), D), math.atan2(-1 * math.sqrt(1 - D**2), D))

def compute_theta_1(target, theta2, L1, L2):
    return (
        math.atan2(target[1], target[0]) - math.atan2(L2 * math.sin(theta2[0]), L1 + L2 * math.cos(theta2[0])),
        math.atan2(target[1], target[0]) - math.atan2(L2 * math.sin(theta2[1]), L1 + L2 * math.cos(theta2[1]))
    )

def screen_to_world(p):
    coordinates = pygame.Vector2(p[0] - BASE[0], BASE[1] - p[1])
    return coordinates

def world_to_screen(p):
    coordinates = pygame.Vector2(p[0] + BASE[0], BASE[1] - p[1])
    return coordinates

def choose_angles(mouse_pos, L1, L2):
    target = screen_to_world(mouse_pos)
    d = math.dist(BASE, mouse_pos)
    
    if d < L1 + L2 and math.fabs(L1 - L2) < d:
        D = compute_D(target, L1, L2)
    
        theta2 = compute_theta_2(D)
        theta1 = compute_theta_1(target, theta2, L1, L2)

        if mouse_pos[0] < BASE[0]:
            i = 0
        else:
            i = 1
        return theta1[i], theta2[i]
    else:
        base_ang = math.atan2(target[1], target[0])
        if not d < L1 + L2 and math.fabs(L1 - L2) < d:
            return base_ang, 0
        if L1 >= L2:
            return base_ang, math.radians(180)
        else:
            return base_ang + math.radians(180), math.radians(180)

def forward_kinematics(theta1, theta2, L1, L2):
    elbow = pygame.Vector2(L1 * math.cos(theta1), L1 * math.sin(theta1))
    tip = pygame.Vector2(
        L1 * math.cos(theta1) + L2 * math.cos(theta1 + theta2), 
        L1 * math.sin(theta1) + L2 * math.sin(theta1 + theta2)
    )
    return elbow, tip

# physics functions

def motor_torques(m1, m2, mp, l1, l2, theta1, theta2):
    G = 9.80665
    lc2_d = lc2_dash(m2, mp, lc(l2), l2)
    t1 = math.fabs(G * (m1 * lc(l1) * math.cos(theta1) + (m2 + mp) * (l1 * math.cos(theta1) + lc2_d * math.cos(theta1 + theta2))))
    t2 = math.fabs(G * ((m2 + mp) * (lc2_d * math.cos(theta1 + theta2))))
    return t1, t2

def lc(length):
    return length / 2

def lc2_dash(m2, mp, lc2, l2):
    return (m2 * lc2 + mp * l2) / (m2 + mp)

def step_toward(current, target, max_step):
    diff = math.atan2(math.sin(target - current), math.cos(target - current))
    return current + max(-max_step, min(max_step, diff)) 

# pygame functions

def param_inputs(active, typed):
    for i, (name, box, row_y) in enumerate(zip(labels, inputs, y)):
        screen.blit(font.render(f"{name}:", True, pri_color), (x, row_y))

        is_active = (i == active)
        border = (120, 160, 255) if is_active else pri_color
        pygame.draw.rect(screen, border, box, 2 if is_active else 1)

        text = typed if is_active else f"{params[name]:g}"
        screen.blit(font_param.render(text, True, pri_color), (box.x + 4, box.y + 3))

        shift = 85

        if name.startswith("L"):
            unit = "m" 
        elif name == "MAX_SPEED":
            unit = "rad/s" 
            shift += 80
        else: 
            unit = "kg"

        screen.blit(font.render(unit, True, pri_color), (x + shift, row_y))

def print_torques(t1, t2):
    t1_label = font.render(f"τ1: {t1:.3} Nm", True, (pri_color))
    t2_label = font.render(f"τ2: {t2:.3} Nm", True, (pri_color))
    screen.blit(t1_label, (20, 170))
    screen.blit(t2_label, (20, 195))

def main():
    running = True

    mouse_pos = pygame.Vector2(BASE)
    theta1, theta2 = A1, A2
    target1, target2 = A1, A2
    active = None
    typed = ""

    while running:
        dt = clock.tick(60) / 1000
        L1_px, L2_px = params["L1"] * SCALE, params["L2"] * SCALE
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                active = None
                typed = ""
                for i, box in enumerate(inputs):
                    if box.collidepoint(event.pos):
                        active = i
                        break
            elif event.type == pygame.TEXTINPUT and active is not None:
                if event.text.isdigit() or (event.text == "." and "." not in typed):
                    typed += event.text
            elif event.type == pygame.KEYDOWN and active is not None:
                if event.key == pygame.K_BACKSPACE:
                    typed = typed[:-1]
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    try:
                        value = float(typed)
                        if value > 0:
                            params[labels[active]] = value
                    except ValueError:
                        pass
                    active = None
                    typed = ""
                elif event.type == pygame.K_ESCAPE:
                    active = None
                    typed = ""
        screen.fill((30, 31, 34))

        param_inputs(active, typed)

        if pygame.mouse.get_pressed()[0]:
            pos = pygame.mouse.get_pos()
            if not any (box.collidepoint(pos) for box in inputs) and pos[1] < BASE[1]:
                mouse_pos = pos
                target1, target2 = choose_angles(mouse_pos, L1_px, L2_px)

        pygame.draw.circle(screen, (255, 0, 255), mouse_pos, 5, 2)

        max_step = params["MAX_SPEED"] * dt
        theta1 = step_toward(theta1, target1, max_step)
        theta2 = step_toward(theta2, target2, max_step)

        elbow, tip = forward_kinematics(theta1, theta2, L1_px, L2_px)
        elbow = world_to_screen(elbow)
        tip = world_to_screen(tip)

        pygame.draw.line(screen, (107, 212, 245), BASE, elbow, 5)
        pygame.draw.line(screen, (133, 245, 107), elbow, tip, 5)
        pygame.draw.circle(screen, (223, 223, 223), tip, 5, 5)
        pygame.draw.circle(screen, (223, 223, 223), elbow, 5, 5)
        # pygame.draw.circle(screen, (223, 223, 223), BASE, 5, 5)
        pygame.draw.line(screen, (223, 223, 223), (BASE[0] - 50, BASE[1]), (BASE[0] + 50, BASE[1]), 5)

        t1, t2 = motor_torques(params["M1"], params["M2"], params["Mp"], params["L1"], params["L2"], theta1, theta2)
        print_torques(t1, t2)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()