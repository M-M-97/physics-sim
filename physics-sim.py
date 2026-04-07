import pygame
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Physics Simulation - Bouncing Ball")

clock = pygame.time.Clock()

# Ball properties
x, y = 400, 100
radius = 20
vx, vy = 2, 0

# Physics constants
gravity = 0.5
bounce_damping = 0.8
friction = 0.999

# Colors
WHITE = (255, 255, 255)
BLUE = (50, 100, 255)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Apply gravity
    vy += gravity

    # Update position
    x += vx
    y += vy

    # Floor collision
    if y + radius > HEIGHT:
        y = HEIGHT - radius
        vy = -vy * bounce_damping
        vx *= friction

    # Ceiling collision
    if y - radius < 0:
        y = radius
        vy = -vy

    # Wall collisions
    if x - radius < 0:
        x = radius
        vx = -vx

    if x + radius > WIDTH:
        x = WIDTH - radius
        vx = -vx

    # Drawing
    screen.fill(WHITE)
    pygame.draw.circle(screen, BLUE, (int(x), int(y)), radius)
    pygame.display.flip()

    clock.tick(60)