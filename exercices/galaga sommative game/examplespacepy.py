import random
import sys
import pygame

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodger")

# Colors
BLACK = (15, 15, 25)
WHITE = (255, 255, 255)
CYAN = (0, 220, 255)
RED = (255, 75, 75)
GOLD = (255, 215, 0)

# Clock and Font
clock = pygame.time.Clock()
FPS = 60
font = pygame.font.SysFont("arial", 28, bold=True)
large_font = pygame.font.SysFont("arial", 48, bold=True)


class Player:

  def __init__(self):
    self.width = 40
    self.height = 40
    self.x = WIDTH // 2 - self.width // 2
    self.y = HEIGHT - 80
    self.speed = 7
    self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

  def move(self, keys):
    if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.rect.left > 0:
      self.rect.x -= self.speed
    if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.rect.right < WIDTH:
      self.rect.x += self.speed

  def draw(self, surface):
    # Draw ship as a sleek triangle
    points = [
        (self.rect.centerx, self.rect.top),
        (self.rect.left, self.rect.bottom),
        (self.rect.right, self.rect.bottom),
    ]
    pygame.draw.polygon(surface, CYAN, points)


class Asteroid:

  def __init__(self):
    self.size = random.randint(25, 55)
    self.x = random.randint(0, WIDTH - self.size)
    self.y = -self.size
    self.speed = random.randint(4, 9)
    self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

  def update(self):
    self.rect.y += self.speed

  def draw(self, surface):
    pygame.draw.ellipse(surface, RED, self.rect)


class Orb:

  def __init__(self):
    self.size = 20
    self.x = random.randint(10, WIDTH - self.size - 10)
    self.y = -self.size
    self.speed = 5
    self.rect = pygame.Rect(self.x, self.y, self.size, self.size)

  def update(self):
    self.rect.y += self.speed

  def draw(self, surface):
    pygame.draw.circle(surface, GOLD, self.rect.center, self.size // 2)


def main():
  player = Player()
  asteroids = []
  orbs = []
  score = 0
  game_over = False

  # Timers for spawning entities
  asteroid_timer = 0
  orb_timer = 0

  running = True
  while running:
    clock.tick(FPS)

    # Event Handling
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        running = False
      if game_over and event.type == pygame.KEYDOWN:
        if event.key == pygame.K_r:
          main()  # Restart game
          return

    if not game_over:
      # Movement
      keys = pygame.key.get_pressed()
      player.move(keys)

      # Spawn Asteroids
      asteroid_timer += 1
      if asteroid_timer > 25:  # Lower number = faster spawns
        asteroids.append(Asteroid())
        asteroid_timer = 0

      # Spawn Bonus Orbs
      orb_timer += 1
      if orb_timer > 90:
        orbs.append(Orb())
        orb_timer = 0

      # Update Asteroids
      for asteroid in asteroids[:]:
        asteroid.update()
        if asteroid.rect.top > HEIGHT:
          asteroids.remove(asteroid)
          score += 1
        elif asteroid.rect.colliderect(player.rect):
          game_over = True

      # Update Orbs
      for orb in orbs[:]:
        orb.update()
        if orb.rect.top > HEIGHT:
          orbs.remove(orb)
        elif orb.rect.colliderect(player.rect):
          orbs.remove(orb)
          score += 10

    # Drawing
    screen.fill(BLACK)

    if not game_over:
      player.draw(screen)
      for asteroid in asteroids:
        asteroid.draw(screen)
      for orb in orbs:
        orb.draw(screen)

      score_text = font.render(f"Score: {score}", True, WHITE)
      screen.blit(score_text, (15, 15))
    else:
      over_text = large_font.render("GAME OVER", True, RED)
      final_score = font.render(f"Final Score: {score}", True, WHITE)
      restart_text = font.render("Press 'R' to Restart", True, CYAN)

      screen.blit(
          over_text, (WIDTH // 2 - over_text.get_width() // 2, HEIGHT // 2 - 80)
      )
      screen.blit(
          final_score,
          (WIDTH // 2 - final_score.get_width() // 2, HEIGHT // 2 - 10),
      )
      screen.blit(
          restart_text,
          (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 50),
      )

    pygame.display.flip()

  pygame.quit()
  sys.exit()


if __name__ == "__main__":
  main()