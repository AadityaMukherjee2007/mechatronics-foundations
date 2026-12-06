import math
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
A1, A2 = math.radians(45), math.radians(45)
L1, L2 = 180, 150
BASE = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100)

def distance(c1, c2):
    return math.sqrt((c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2)

def check_solvability(target):
    d = distance(BASE, target)
    return d < L1 + L2 and math.fabs(L1 - L2) < d

def compute_D(target):
    D = (target[0]**2 + target[1]**2 - L1**2 - L2**2) / (2 * L1 * L2)
    return D

def compute_theta_2(D):
    return (math.atan2(math.sqrt(1 - D**2), D), math.atan2(-1 * math.sqrt(1 - D**2), D))

def compute_theta_1(target, theta2):
    return (
        math.atan2(target[1], target[0]) - math.atan2(L2 * math.sin(theta2[0]), L1 + L2 * math.cos(theta2[0])),
        math.atan2(target[1], target[0]) - math.atan2(L2 * math.sin(theta2[1]), L1 + L2 * math.cos(theta2[1]))
    )

def screen_to_world(p):
    p[0] = p[0] - BASE[0]
    p[1] = BASE[1] - p[1]
    return p

def get_arm_coordinates(mouse_pos):
    target = screen_to_world(list(mouse_pos))

    if check_solvability(mouse_pos):
        D = compute_D(target)
    
        theta2 = compute_theta_2(D)
        theta1 = compute_theta_1(target, theta2)

        if mouse_pos[0] < SCREEN_WIDTH / 2:
            elbow_ang = theta1[0]
        else:
            elbow_ang = theta1[1]

        elbow = BASE + pygame.Vector2(L1 * math.cos(elbow_ang), -1 * L1 * math.sin(elbow_ang))
        tip = BASE + pygame.Vector2(
            L1 * math.cos(theta1[0]) + L2 * math.cos(theta1[0] + theta2[0]), 
            -1 * (L1 * math.sin(theta1[0]) + L2 * math.sin(theta1[0] + theta2[0]))
        )
    else:
        d = distance(BASE, mouse_pos)
        base_ang = -1 * math.atan2(mouse_pos[1] - BASE[1], mouse_pos[0] - BASE[0])
        if math.fabs(L1 - L2) < d:
            elbow = BASE + pygame.Vector2(L1 * math.cos(base_ang), -1 * L1 * math.sin(base_ang))
            tip = BASE + pygame.Vector2(
                L1 * math.cos(base_ang) + L2 * math.cos(base_ang), 
                -1 * (L1 * math.sin(base_ang) + L2 * math.sin(base_ang))
            )
        else:
            if L1 >= L2:
                elbow = BASE + pygame.Vector2(L1 * math.cos(base_ang), -1 * L1 * math.sin(base_ang))
                tip = BASE + pygame.Vector2(
                    L1 * math.cos(base_ang) + L2 * math.cos(base_ang + math.radians(180)), 
                    -1 * (L1 * math.sin(base_ang) + L2 * math.sin(base_ang + math.radians(180)))
                )
            else:
                elbow, tip = (None, None), (None, None)
    return (elbow, tip)


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True

    mouse_pos = pygame.Vector2(BASE)
    elbow = BASE + pygame.Vector2(L1 * math.cos(A1), -L1 * math.sin(A1))
    tip = elbow + pygame.Vector2(L2 * math.cos(A1 + A2), -L2 * math.sin(A1 + A2))
    
    screen.fill((30, 31, 34))
    pygame.draw.line(screen, (255, 0, 255), BASE, elbow, 2)
    pygame.draw.line(screen, (255, 0, 255), elbow, tip, 2)
    pygame.display.flip()

    old_elbow, old_tip = elbow, tip

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((30, 31, 34))

        if pygame.mouse.get_pressed()[0]:
            mouse_pos = pygame.mouse.get_pos()
            print(f"Mouse: {mouse_pos}")
            elbow, tip = get_arm_coordinates(mouse_pos)
            

        pygame.draw.circle(screen, (255, 0, 255), mouse_pos, 5, 2)

        if elbow == (None, None) and tip == (None, None):
            elbow, tip = old_elbow, old_tip
        else:
            old_elbow, old_tip = elbow, tip

        pygame.draw.line(screen, (107, 212, 245), BASE, elbow, 5)
        pygame.draw.line(screen, (133, 245, 107), elbow, tip, 5)


        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()