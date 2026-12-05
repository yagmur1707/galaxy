import pygame
import random
import math

# Window settings
WIDTH, HEIGHT = 1000, 800
CENTER_X, CENTER_Y = WIDTH // 2, HEIGHT // 2

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Spiral Galaxy Simulation")
clock = pygame.time.Clock()

# Cosmic Purple, Blue, Cyan & Green color palette
COLORS = [
    (180, 100, 255),  # Vivid Purple
    (130, 70, 240),   # Deep Violet
    (80, 150, 255),   # Electric Blue
    (60, 220, 255),   # Cyan
    (80, 255, 180),   # Mint / Emerald Green
    (140, 255, 130),  # Neon Green
    (220, 240, 255)   # Pale Starlight Blue
]

class Star:
    def __init__(self):
        arm_count = 4
        arm = random.randint(0, arm_count - 1)
        
        self.distance = random.betavariate(1.5, 4.0) * 380 + 10
        
        arm_angle = (2 * math.pi / arm_count) * arm
        twist = self.distance * 0.015
        offset = random.gauss(0, 0.35)
        
        self.angle = arm_angle + twist + offset
        self.speed = 0.015 / (self.distance * 0.02 + 0.5)
        self.size = random.choices([1, 2, 3], weights=[70, 25, 5])[0]
        
        # Core stars lean towards bright cyan/lavender, outer arms mix purple/blue/green
        if self.distance < 80:
            self.color = random.choice([
                (200, 170, 255),
                (140, 230, 255),
                (160, 255, 220)
            ])
        else:
            self.color = random.choice(COLORS)

    def update(self):
        self.angle += self.speed

    def draw(self, surface, tilt, rotation_offset, zoom):
        current_angle = self.angle + rotation_offset
        scaled_dist = self.distance * zoom
        
        raw_x = math.cos(current_angle) * scaled_dist
        raw_y = math.sin(current_angle) * scaled_dist * tilt

        screen_x = int(CENTER_X + raw_x)
        screen_y = int(CENTER_Y + raw_y)

        if 0 <= screen_x < WIDTH and 0 <= screen_y < HEIGHT:
            pygame.draw.circle(surface, self.color, (screen_x, screen_y), self.size)

# Create 2500 stars
stars = [Star() for _ in range(2500)]

# Static background stars (with subtle cool tint)
bg_stars = [
    (random.randint(0, WIDTH), random.randint(0, HEIGHT), random.randint(50, 130))
    for _ in range(200)
]

tilt = 0.55
rotation_offset = 0.0
zoom = 1.0

is_dragging = False
last_mouse_pos = (0, 0)
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                is_dragging = True
                last_mouse_pos = event.pos

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                is_dragging = False

        elif event.type == pygame.MOUSEMOTION and is_dragging:
            dx = event.pos[0] - last_mouse_pos[0]
            dy = event.pos[1] - last_mouse_pos[1]
            
            rotation_offset += dx * 0.005
            tilt = max(0.1, min(1.0, tilt + dy * 0.003))
            last_mouse_pos = event.pos

        elif event.type == pygame.MOUSEWHEEL:
            zoom = max(0.4, min(2.5, zoom + event.y * 0.1))

    # Deep cosmic violet-black trail surface
    trail_surface = pygame.Surface((WIDTH, HEIGHT))
    trail_surface.set_alpha(65)
    trail_surface.fill((8, 5, 20))
    screen.blit(trail_surface, (0, 0))

    # Draw background stars
    for bx, by, brightness in bg_stars:
        screen.set_at((bx, by), (brightness, brightness + 10, brightness + 35))

    # Draw galactic core glow (Purple & Cyan aura)
    core_radius = int(38 * zoom)
    for r in range(core_radius, 0, -5):
        glow = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow, (150, 120, 255, 18), (r, r), r)
        screen.blit(glow, (CENTER_X - r, CENTER_Y - r))

    # Update and draw stars
    for star in stars:
        star.update()
        star.draw(screen, tilt, rotation_offset, zoom)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()