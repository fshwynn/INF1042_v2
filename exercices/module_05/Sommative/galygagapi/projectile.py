import pygame
    COULEUR_LASER,
    COULEUR_LASER_ENNEMI,
    HAUTEUR,
    HAUTEUR_LASER,
    LARGEUR_LASER,
)

class Projectile(pygame.sprite.Sprite):

    super().__init__()
    pygame.draw.rect(
        self.image,
        couleur,
        border_radius=2,
    )
    self.rect = self.image.get_rect(centerx=x, centery=y)
    self.pos_y = float(self.rect.y)
    self.vitesse_y = vitesse_y

  def mettre_a_jour(self, dt):
    self.pos_y += self.vitesse_y * dt
    self.rect.y = int(self.pos_y)
    if self.rect.bottom < 0 or self.rect.top > HAUTEUR:
      self.kill()