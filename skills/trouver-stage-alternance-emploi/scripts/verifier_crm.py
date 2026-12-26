#!/usr/bin/env python3
"""Contrôle un CRM de candidatures au format CSV, sans le modifier."""
import csv
import sys
from datetime import date

COLONNES = ["entreprise", "ville", "domaine", "contact", "poste", "mail", "statut_mail",
            "source", "etat", "envoye_le", "prochaine_action", "notes"]
STATUTS_MAIL = {"publie", "verifie", "devine", "invalide", "absent"}
ETATS = {"a_trier", "bloque", "brouillon", "envoye", "entretien", "documents_demandes",
         "refus", "accepte", "retire"}
ETATS_AVANT_CONTACT = {"a_trier", "bloque", "retire"}


def date_valide(texte):
    try:
        date.fromisoformat(texte)
        return True
    except ValueError:
        return False


def verifier(lignes):
    erreurs = []
    premiere_ligne = {}
    for numero, brute in enumerate(lignes, start=2):
        ligne = {c: (brute.get(c) or "").strip() for c in COLONNES}
        mail = ligne["mail"].lower()
        statut, etat = ligne["statut_mail"], ligne["etat"]

        def signaler(message):
            erreurs.append(f"ligne {numero} : {message}")

        if not ligne["entreprise"]:
            signaler("entreprise manquante")
        if not ligne["source"]:
            signaler("source manquante")
        if statut not in STATUTS_MAIL:
            signaler(f"statut_mail inconnu « {statut} »")
        if etat not in ETATS:
            signaler(f"etat inconnu « {etat} »")
        if bool(mail) == (statut == "absent"):
            signaler("mail et statut_mail incohérents")
        if etat in ETATS - ETATS_AVANT_CONTACT and statut not in {"publie", "verifie"}:
            signaler(f"mail « {statut} » interdit à l'état « {etat} »")
        if etat == "envoye" and not ligne["envoye_le"]:
            signaler("date d'envoi manquante")
        if ligne["envoye_le"] and not date_valide(ligne["envoye_le"]):
            signaler("envoye_le doit être au format AAAA-MM-JJ")

        cle = mail or (ligne["entreprise"].lower(), ligne["contact"].lower())
        if cle in premiere_ligne:
            signaler(f"doublon de la ligne {premiere_ligne[cle]}")
        else:
            premiere_ligne[cle] = numero
    return erreurs


def main():
    if len(sys.argv) != 2:
        print("Usage : verifier_crm.py fichier.csv", file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as fichier:
            lecteur = csv.DictReader(fichier)
            manquantes = [c for c in COLONNES if c not in (lecteur.fieldnames or [])]
            if manquantes:
                print("Colonnes manquantes : " + ", ".join(manquantes))
                return 1
            lignes = list(lecteur)
    except (OSError, UnicodeDecodeError) as erreur:
        print(f"Lecture impossible : {erreur}", file=sys.stderr)
        return 2
    erreurs = verifier(lignes)
    print("\n".join(erreurs) if erreurs else f"CRM valide : {len(lignes)} ligne(s)")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
