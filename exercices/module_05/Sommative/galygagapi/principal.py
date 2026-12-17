import random
import sys
import pygame
from ennemi import Ennemi
from joueur import Joueur
from parametre import (
    BLANC,
    CHANCE_BONUS,
    COULEUR_FOND,
    CYAN,
    FACTEUR_EVOLUTION,
    HAUTEUR,
    IPS,
    LARGEUR,
    NIVEAUX,
    OR,
    ROUGE,
    VITESSE_LASER_ENNEMI,
)
from projectile import Bonus


def obtenir_multiplicateur(niveau):
    return FACTEUR_EVOLUTION ** (niveau - 1)


def creer_formation(num_niveau):
    base = NIVEAUX[min(num_niveau, max(NIVEAUX))]
    mult = obtenir_multiplicateur(num_niveau)
    groupe = pygame.sprite.Group()
    debut_x = (LARGEUR - ((base["colonnes"] - 1) * 68 + 36)) // 2

    for ligne in range(base["lignes"]):
        for colonne in range(base["colonnes"]):
            groupe.add(
                Ennemi(
                    debut_x + colonne * 68,
                    75 + ligne * 48,
                    base["vitesse_ennemi"] * mult,
                    base["pv_ennemi"],
                    int(round(base["points_elimination"] * mult)),
                    VITESSE_LASER_ENNEMI * mult,
                )
            )
    return groupe


def texte_centre(ecran, police, texte, couleur, y):
    surf = police.render(texte, True, couleur)
    ecran.blit(surf, surf.get_rect(center=(LARGEUR // 2, y)))


def main():
    pygame.init()
    ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
    pygame.display.set_caption("Galaga")
    horloge = pygame.time.Clock()
    hud_font = pygame.font.SysFont("arial", 18, bold=True)
    titre_font = pygame.font.SysFont("arial", 52, bold=True)
    info_font = pygame.font.SysFont("arial", 22, bold=True)

    etat, score, niveau, tir_timer = "ACCUEIL", 0, 1, 0.0
    joueur_grp = pygame.sprite.GroupSingle()
    ennemis = pygame.sprite.Group()
    lasers_j = pygame.sprite.Group()
    lasers_e = pygame.sprite.Group()
    bonus_grp = pygame.sprite.Group()

    def reinitialiser():
        nonlocal score, niveau, tir_timer
        score, niveau, tir_timer = 0, 1, 0.0
        joueur_grp.add(Joueur(LARGEUR // 2 - 23, HAUTEUR - 68))
        lasers_j.empty()
        lasers_e.empty()
        bonus_grp.empty()
        ennemis.empty()
        ennemis.add(creer_formation(niveau).sprites())

    reinitialiser()
    while True:
        dt = min(horloge.tick(IPS) / 1000.0, 0.05)
        mult_actuel = obtenir_multiplicateur(niveau)
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if ev.type == pygame.KEYDOWN:
                if etat in ("ACCUEIL", "FIN_PARTIE") and ev.key in (
                    pygame.K_RETURN,
                    pygame.K_SPACE,
                ):
                    reinitialiser()
                    etat = "JEU"
                elif etat == "JEU" and ev.key in (
                    pygame.K_e,
                    pygame.K_LSHIFT,
                    pygame.K_RSHIFT,
                ):
                    joueur_grp.sprite.activer_capacite_laser(
                        lasers_j, mult_actuel
                    )

        touches = pygame.key.get_pressed()
        ecran.fill(COULEUR_FOND)

        if etat == "ACCUEIL":
            texte_centre(ecran, titre_font, "GALAGA", CYAN, 200)
            texte_centre(
                ecran,
                info_font,
                "Déplacer : Flèches ou A / D  |  Tir : ESPACE",
                BLANC,
                300,
            )
            texte_centre(
                ecran, info_font, "Capacité Laser : E ou MAJ", CYAN, 345
            )
            texte_centre(
                ecran,
                info_font,
                "Bonus : Tir rapide, Multi & +1 Vie",
                OR,
                390,
            )
            texte_centre(
                ecran, info_font, "Évolution : +2,5 % par niveau", BLANC, 435
            )
            texte_centre(
                ecran,
                info_font,
                "Appuyez sur ENTRÉE ou ESPACE pour jouer",
                CYAN,
                515,
            )

        elif etat == "JEU":
            joueur = joueur_grp.sprite
            joueur.mettre_a_jour(dt, touches)
            if touches[pygame.K_SPACE]:
                joueur.tirer(lasers_j)

            for entite in list(lasers_j) + list(lasers_e) + list(bonus_grp):
                entite.mettre_a_jour(dt)

            touche_bord = False
            for ennemi in ennemis:
                ennemi.deplacer_horizontalement(dt)
                touche_bord = (
                    touche_bord
                    or ennemi.rect.right >= LARGEUR - 14
                    or ennemi.rect.left <= 14
                )
            if touche_bord:
                for ennemi in ennemis:
                    ennemi.descendre()

            base = NIVEAUX[min(niveau, max(NIVEAUX))]
            intervalle_actuel = base["intervalle_tir"] / mult_actuel
            tir_timer += dt
            if tir_timer >= intervalle_actuel and ennemis:
                tir_timer = 0.0
                random.choice(ennemis.sprites()).tirer(lasers_e)

            for ennemi in list(ennemis):
                for laser in list(lasers_j):
                    if not laser.alive():
                        continue
                    if ennemi.rect.colliderect(laser.rect):
                        if laser.transpercant:
                            if id(ennemi) in laser.ennemis_touches:
                                continue
                            laser.ennemis_touches.add(id(ennemi))
                        else:
                            laser.kill()

                        if ennemi.toucher(laser.degats):
                            score += ennemi.points
                            if random.random() < CHANCE_BONUS:
                                bonus_grp.add(
                                    Bonus(
                                        ennemi.rect.centerx,
                                        ennemi.rect.centery,
                                        mult_actuel,
                                    )
                                )
                            break

            for b in pygame.sprite.spritecollide(joueur, bonus_grp, True):
                score += joueur.appliquer_bonus(b)

            if (
                pygame.sprite.spritecollide(joueur, lasers_e, True)
                and joueur.subir_degats()
                and joueur.vies <= 0
            ):
                etat = "FIN_PARTIE"

            for ennemi in ennemis:
                if (
                    ennemi.rect.colliderect(joueur.rect)
                    or ennemi.rect.bottom >= HAUTEUR - 20
                ):
                    joueur.vies, etat = 0, "FIN_PARTIE"
                    break

            if etat == "JEU" and not ennemis:
                niveau += 1
                tir_timer = 0.0
                lasers_j.empty()
                lasers_e.empty()
                ennemis.add(creer_formation(niveau).sprites())

            ennemis.draw(ecran)
            bonus_grp.draw(ecran)
            lasers_j.draw(ecran)
            lasers_e.draw(ecran)
            joueur_grp.draw(ecran)

            laser_etat = (
                "LASER: PRET"
                if joueur.recharge_laser <= 0
                else f"LASER: {joueur.recharge_laser:.1f}s"
            )
            bonus_extra = []
            if joueur.temps_tir_rapide > 0:
                bonus_extra.append(f"RAPIDE x{joueur.cadence_bonus:.2f}")
            if joueur.tir_multiple_actif:
                bonus_extra.append("MULTI")
            extra_txt = f" | {' - '.join(bonus_extra)}" if bonus_extra else ""
            hud = (
                f"SCORE: {score} | VIES: {joueur.vies} | NIV: {niveau}"
                f" (+{(mult_actuel - 1) * 100:.1f}%) | {laser_etat}{extra_txt}"
            )
            ecran.blit(hud_font.render(hud, True, BLANC), (14, 14))

        else:
            texte_centre(ecran, titre_font, "FIN DE PARTIE", ROUGE, 240)
            texte_centre(
                ecran,
                info_font,
                f"Score final : {score}  |  Niveau atteint : {niveau}",
                BLANC,
                320,
            )
            texte_centre(
                ecran, info_font, "Appuyez sur ENTRÉE pour rejouer", CYAN, 410
            )

        pygame.display.flip()


if __name__ == "__main__":
    main()