import math
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 500
A1, A2 = math.radians(45), math.radians(45)
L1, L2 = 180, 150
BASE = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 100)


def compute_D(target):
    D = (target[0]**2 + target[1]**2 - L1**2 - L2**2) / (2 * L1 * L2)
    return D

def compute_theta_2(D):
    D = max(-1, min(1, D))
    return (math.atan2(math.sqrt(1 - D**2), D), math.atan2(-1 * math.sqrt(1 - D**2), D))

def compute_theta_1(target, theta2):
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

def choose_angles(mouse_pos):
    target = screen_to_world(mouse_pos)
    d = math.dist(BASE, mouse_pos)
    
    if d < L1 + L2 and math.fabs(L1 - L2) < d:
        D = compute_D(target)
    
        theta2 = compute_theta_2(D)
        theta1 = compute_theta_1(target, theta2)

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

def forward_kinematics(theta1, theta2):
    elbow = pygame.Vector2(L1 * math.cos(theta1), L1 * math.sin(theta1))
    tip = pygame.Vector2(
        L1 * math.cos(theta1) + L2 * math.cos(theta1 + theta2), 
        L1 * math.sin(theta1) + L2 * math.sin(theta1 + theta2)
    )
    return elbow, tip

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    running = True

    mouse_pos = pygame.Vector2(BASE)
    theta1, theta2 = A1, A2
    elbow, tip = forward_kinematics(theta1, theta2)
    elbow = world_to_screen(elbow)
    tip = world_to_screen(tip)
    
    screen.fill((30, 31, 34))
    pygame.draw.line(screen, (255, 0, 255), BASE, elbow, 2)
    pygame.draw.line(screen, (255, 0, 255), elbow, tip, 2)
    pygame.display.flip()


    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((30, 31, 34))

        if pygame.mouse.get_pressed()[0]:
            mouse_pos = pygame.mouse.get_pos()
            theta1, theta2 = choose_angles(mouse_pos)

        pygame.draw.circle(screen, (255, 0, 255), mouse_pos, 5, 2)

        elbow, tip = forward_kinematics(theta1, theta2)
        elbow = world_to_screen(elbow)
        tip = world_to_screen(tip)

        pygame.draw.line(screen, (107, 212, 245), BASE, elbow, 5)
        pygame.draw.line(screen, (133, 245, 107), elbow, tip, 5)


        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()