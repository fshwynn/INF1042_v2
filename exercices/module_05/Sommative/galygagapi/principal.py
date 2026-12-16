import random
import sys
import pygame
from ennemi import Ennemi
from joueur import Joueur
from settings import (
    BLANC,
    COULEUR_FOND,
    CYAN,
    HAUTEUR,
    IPS,
    LARGEUR,
    NIVEAUX,
    OR,
    ROUGE,
)

def creer_formation(num_niveau):
  """Crée la grille d'ennemis selon la configuration du niveau."""
  config = NIVEAUX[num_niveau]
  groupe = pygame.sprite.Group()
  espacement_x = 68
  espacement_y = 48
  largeur_totale = (config["colonnes"] - 1) * espacement_x + 36
  debut_x = (LARGEUR - largeur_totale) // 2
  debut_y = 75

  for ligne in range(config["lignes"]):
    for colonne in range(config["colonnes"]):
      x = debut_x + colonne * espacement_x
      y = debut_y + ligne * espacement_y
      ennemi = Ennemi(
          x=x,
          y=y,
          vitesse_x=config["vitesse_ennemi"],
          pv=config["pv_ennemi"],
          points=config["points_elimination"],
      )
      groupe.add(ennemi)
  return groupe

def afficher_texte_centre(surface, police, texte, couleur, y):
  rendu = police.render(texte, True, couleur)
  rect = rendu.get_rect(center=(LARGEUR // 2, y))
  surface.blit(rendu, rect)

def main():
  pygame.init()
  ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
  pygame.display.set_caption("Galaga Strike — Projet Final")
  horloge = pygame.time.Clock()

  police_hud = pygame.font.SysFont("arial", 22, bold=True)
  police_titre = pygame.font.SysFont("arial", 46, bold=True)
  police_info = pygame.font.SysFont("arial", 24, bold=True)

  etat = "ACCUEIL"  # ACCUEIL | JEU | VICTOIRE | FIN_PARTIE
  score = 0
  niveau = 1
  chronometre_tir_ennemi = 0.0

  groupe_joueur = pygame.sprite.GroupSingle()
  ennemis = pygame.sprite.Group()
  lasers_joueur = pygame.sprite.Group()
  lasers_ennemis = pygame.sprite.Group()

  def demarrer_nouvelle_partie():
    nonlocal score, niveau, chronometre_tir_ennemi
    score = 0
    niveau = 1
    chronometre_tir_ennemi = 0.0
    joueur = Joueur(LARGEUR // 2 - 23, HAUTEUR - 68)
    groupe_joueur.add(joueur)
    lasers_joueur.empty()
    lasers_ennemis.empty()
    ennemis.empty()
    ennemis.add(creer_formation(niveau).sprites())

  demarrer_nouvelle_partie()

  en_cours = True
  while en_cours:
    dt = min(horloge.tick(IPS) / 1000.0, 0.05)

    for evenement in pygame.event.get():
      if evenement.type == pygame.QUIT:
        en_cours = False
      if evenement.type == pygame.KEYDOWN:
        if etat in ("ACCUEIL", "VICTOIRE", "FIN_PARTIE") and evenement.key in (
            pygame.K_RETURN,
            pygame.K_SPACE,
        ):
          demarrer_nouvelle_partie()
          etat = "JEU"
        elif etat == "JEU" and evenement.key == pygame.K_SPACE:
          if groupe_joueur.sprite:
            groupe_joueur.sprite.tirer(lasers_joueur)

    touches = pygame.key.get_pressed()
    ecran.fill(COULEUR_FOND)

    if etat == "ACCUEIL":
      afficher_texte_centre(ecran, police_titre, "GALAGA STRIKE", CYAN, 230)
      afficher_texte_centre(
          ecran,
          police_info,
          "Déplacement : Flèches ou A / D   |   Tir : ESPACE",
          BLANC,
          330,
      )
      afficher_texte_centre(
          ecran,
          police_info,
          "2 Niveaux — Éliminez toutes les vagues !",
          OR,
          375,
      )
      afficher_texte_centre(
          ecran,
          police_info,
          "Appuyez sur ENTRÉE ou ESPACE pour jouer",
          CYAN,
          470,
      )

    elif etat == "JEU":
      joueur = groupe_joueur.sprite
      joueur.mettre_a_jour(dt, touches)
      if touches[pygame.K_SPACE]:
        joueur.tirer(lasers_joueur)

      for laser in list(lasers_joueur):
        laser.mettre_a_jour(dt)
      for laser in list(lasers_ennemis):
        laser.mettre_a_jour(dt)

      touche_bord = False
      for ennemi in ennemis:
        ennemi.deplacer_horizontalement(dt)
        if ennemi.rect.right >= LARGEUR - 14 or ennemi.rect.left <= 14:
          touche_bord = True
      if touche_bord:
        for ennemi in ennemis:
          ennemi.descendre()

      config = NIVEAUX[niveau]
      chronometre_tir_ennemi += dt
      if chronometre_tir_ennemi >= config["intervalle_tir"] and len(ennemis) > 0:
        chronometre_tir_ennemi = 0.0
        tireur = random.choice(ennemis.sprites())
        tireur.tirer(lasers_ennemis)

      collisions = pygame.sprite.groupcollide(
          ennemis, lasers_joueur, False, True
      )
      for ennemi in collisions:
        if ennemi.toucher(1):
          score += ennemi.points

      if pygame.sprite.spritecollide(joueur, lasers_ennemis, True):
        if joueur.subir_degats() and joueur.vies <= 0:
          etat = "FIN_PARTIE"

      for ennemi in ennemis:
        if (
            ennemi.rect.colliderect(joueur.rect)
            or ennemi.rect.bottom >= HAUTEUR - 20
        ):
          joueur.vies = 0
          etat = "FIN_PARTIE"
          break

      if etat == "JEU" and len(ennemis) == 0:
        if niveau < max(NIVEAUX.keys()):
          niveau += 1
          chronometre_tir_ennemi = 0.0
          lasers_joueur.empty()
          lasers_ennemis.empty()
          ennemis.add(creer_formation(niveau).sprites())
        else:
          etat = "VICTOIRE"

      ennemis.draw(ecran)
      lasers_joueur.draw(ecran)
      lasers_ennemis.draw(ecran)
      groupe_joueur.draw(ecran)

      hud = (
          f"SCORE : {score}    |    VIES : {joueur.vies}    |    NIVEAU :"
          f" {niveau}/{len(NIVEAUX)}"
      )
      ecran.blit(police_hud.render(hud, True, BLANC), (16, 14))

    elif etat == "VICTOIRE":
      afficher_texte_centre(ecran, police_titre, "VICTOIRE !", OR, 240)
      afficher_texte_centre(
          ecran, police_info, f"Score final : {score}", BLANC, 320
      )
      afficher_texte_centre(
          ecran, police_info, "Appuyez sur ENTRÉE pour rejouer", CYAN, 410
      )

    elif etat == "FIN_PARTIE":
      afficher_texte_centre(ecran, police_titre, "FIN DE PARTIE", ROUGE, 240)
      afficher_texte_centre(
          ecran, police_info, f"Score final : {score}", BLANC, 320
      )
      afficher_texte_centre(
          ecran, police_info, "Appuyez sur ENTRÉE pour rejouer", CYAN, 410
      )

    pygame.display.flip()

  pygame.quit()
  sys.exit()

if __name__ == "__main__":
  main()