# Mini game: Moving dot
import pygame
import sys

# Initialize Pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 600, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Dot Game")

# Set up clock
clock = pygame.time.Clock()

# Red dot properties
dot_radius = 10
dot_x = WIDTH // 2
dot_y = HEIGHT // 2
dot_speed = 5

# Green dot properties
green_dot_x = WIDTH // 4
green_dot_y = HEIGHT // 4
green_dot_speed = 2  # Lower speed for less movement

# Green dot evasion logic
from math import hypot, atan2, cos, sin, radians
import random
def update_green_dot(
  green_x, green_y, red_x, red_y,
  min_move,
  dot_radius, window_width, window_height,
  trigger_dist=100, max_move=20
):
  """
  Move the green dot away from the red dot in a fish-like, smooth, and random direction.
  Parameters:
    green_x, green_y: Current position of the green dot
    red_x, red_y: Current position of the red dot
    min_move: Minimum movement distance per frame
    dot_radius: Radius of the dot (used for bounds)
    window_width, window_height: Size of the game window
    trigger_dist: Distance at which the green dot starts to evade
    max_move: Maximum movement distance per frame
  Returns:
    Updated (green_x, green_y)
  """
  if not hasattr(update_green_dot, 'angle'):
    update_green_dot.angle = 0
    update_green_dot.frames_left = 0
  dx = green_x - red_x
  dy = green_y - red_y
  dist = hypot(dx, dy)
  if 0 < dist < trigger_dist:
    move_dist = min(min_move * 2, max_move, trigger_dist - dist + 5)  # Move farther
    base_angle = atan2(dy, dx)
    # Change direction only every 10 frames for smoother, fish-like movement
    if update_green_dot.frames_left <= 0:
      update_green_dot.angle = base_angle + radians(random.uniform(-70, 70))
      update_green_dot.frames_left = random.randint(7, 15)
    else:
      update_green_dot.frames_left -= 1
    move_x = move_dist * cos(update_green_dot.angle)
    move_y = move_dist * sin(update_green_dot.angle)
    green_x += int(round(move_x))
    green_y += int(round(move_y))
  # Keep within bounds
  green_x = max(dot_radius, min(window_width - dot_radius, green_x))
  green_y = max(dot_radius, min(window_height - dot_radius, green_y))
  return green_x, green_y


# Main game loop
running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

  # Key press handling
  keys = pygame.key.get_pressed()
  if keys[pygame.K_LEFT] or keys[pygame.K_a]:
    dot_x -= dot_speed
  if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
    dot_x += dot_speed
  if keys[pygame.K_UP] or keys[pygame.K_w]:
    dot_y -= dot_speed
  if keys[pygame.K_DOWN] or keys[pygame.K_s]:
    dot_y += dot_speed

  # Keep red dot within window bounds
  dot_x = max(dot_radius, min(WIDTH - dot_radius, dot_x))
  dot_y = max(dot_radius, min(HEIGHT - dot_radius, dot_y))

  # Update green dot position only if red dot is close
  green_dot_x, green_dot_y = update_green_dot(
    green_dot_x, green_dot_y, dot_x, dot_y, green_dot_speed, dot_radius, WIDTH, HEIGHT
  )

  win.fill((30, 30, 30))  # Clear screen with dark background
  # Draw red dot (player)
  pygame.draw.circle(win, (255, 100, 100), (dot_x, dot_y), dot_radius)
  # Draw green dot (evader)
  pygame.draw.circle(win, (0, 220, 80), (green_dot_x, green_dot_y), dot_radius)
  pygame.display.flip()
  clock.tick(60)

pygame.quit()
sys.exit()