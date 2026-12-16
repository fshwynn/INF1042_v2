import pygame
from parametre import (
    CYAN,
    DELAI_TIR,
    DUREE_BONUS_BASE,
    HAUTEUR,
    HAUTEUR_JOUEUR,
    LARGEUR,
    LARGEUR_JOUEUR,
    RECHARGE_CAPACITE_LASER,
    ROUGE,
    VIES_JOUEUR,
    VIES_MAX,
    VITESSE_JOUEUR,
    VITESSE_LASER,
)
from projectile import Projectile


class Joueur(pygame.sprite.Sprite):

  def __init__(self, x, y):
    super().__init__()
    self.image = pygame.Surface(
        (LARGEUR_JOUEUR, HAUTEUR_JOUEUR), pygame.SRCALPHA
    )
    pygame.draw.polygon(
        self.image,
        CYAN,
        [
            (LARGEUR_JOUEUR // 2, 0),
            (0, HAUTEUR_JOUEUR),
            (LARGEUR_JOUEUR, HAUTEUR_JOUEUR),
        ],
    )
    pygame.draw.rect(
        self.image,
        ROUGE,
        (LARGEUR_JOUEUR // 2 - 4, HAUTEUR_JOUEUR // 2 - 2, 8, 12),
    )
    self.rect = self.image.get_rect(topleft=(x, y))
    self.pos_x = float(x)
    self.vitesse, self.vies = VITESSE_JOUEUR, VIES_JOUEUR
    self.recharge = self.temps_invulnerable = 0.0
    self.temps_tir_rapide = self.recharge_laser = 0.0
    self.tir_multiple_actif = False
    self.cadence_bonus = 1.0

  def mettre_a_jour(self, dt, touches):
    self.recharge = max(0.0, self.recharge - dt)
    self.temps_invulnerable = max(0.0, self.temps_invulnerable - dt)
    self.temps_tir_rapide = max(0.0, self.temps_tir_rapide - dt)
    self.recharge_laser = max(0.0, self.recharge_laser - dt)
    if self.temps_tir_rapide <= 0.0:
      self.cadence_bonus = 1.0

    dx = (touches[pygame.K_RIGHT] or touches[pygame.K_d]) - (
        touches[pygame.K_LEFT] or touches[pygame.K_a]
    )
    self.pos_x = max(
        0.0,
        min(
            self.pos_x + dx * self.vitesse * dt,
            float(LARGEUR - LARGEUR_JOUEUR),
        ),
    )
    self.rect.x, self.rect.y = int(self.pos_x), HAUTEUR - HAUTEUR_JOUEUR - 28
    clignote = (
        self.temps_invulnerable > 0.0
        and int(self.temps_invulnerable * 12) % 2
    )
    self.image.set_alpha(90 if clignote else 255)

  def tirer(self, projectiles_joueur):
    if self.recharge <= 0.0:
      self.recharge = DELAI_TIR / self.cadence_bonus
      depart_y = self.rect.top - 4

      projectiles_joueur.add(
          Projectile(self.rect.centerx, depart_y, -VITESSE_LASER, degats=1)
      )
      if self.tir_multiple_actif:
        projectiles_joueur.add(
            Projectile(
                self.rect.centerx - 12,
                depart_y + 4,
                -VITESSE_LASER,
                vitesse_x=-110.0,
                degats=1,
            )
        )
        projectiles_joueur.add(
            Projectile(
                self.rect.centerx + 12,
                depart_y + 4,
                -VITESSE_LASER,
                vitesse_x=110.0,
                degats=1,
            )
        )

  def activer_capacite_laser(self, projectiles_joueur, multiplicateur=1.0):
    if self.recharge_laser <= 0.0:
      self.recharge_laser = RECHARGE_CAPACITE_LASER / multiplicateur
      projectiles_joueur.add(
          Projectile(
              self.rect.centerx,
              self.rect.top - 8,
              -VITESSE_LASER * 1.25,
              degats=2,
              transpercant=True,
          )
      )
      return True
    return False

  def appliquer_bonus(self, bonus):
    if bonus.type_bonus == "TIR_RAPIDE":
      self.temps_tir_rapide = DUREE_BONUS_BASE * bonus.multiplicateur
      self.cadence_bonus = 2.0 * bonus.multiplicateur
      return 50
    if bonus.type_bonus == "TIR_MULTIPLE":
      self.tir_multiple_actif = True
      return 75
    if self.vies < VIES_MAX:
      self.vies += 1
      return 50
    return int(150 * bonus.multiplicateur)

  def subir_degats(self):
    if self.temps_invulnerable > 0.0:
      return False
    self.vies -= 1
    self.temps_invulnerable = 1.2
    return True