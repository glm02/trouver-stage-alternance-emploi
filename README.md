# Trouver un stage, une alternance ou un emploi avec des agents IA

Un skill pour organiser sa recherche avec un agent pilote et deux sous-agents. Il fonctionne avec toute IA capable de lire des fichiers, avec ou sans sous-agents.

```mermaid
flowchart LR
    U["Toi"] <--> P["Pilote"]
    P <-->|"missions et pistes"| R["Recherche contacts"]
    P -->|"changements"| C["Mise à jour CRM"]
    P --> B["Brouillons"]
    B -->|"relecture et envoi"| U
```

**L'IA prépare, tu envoies.** Aucun agent n'envoie de mail, et une adresse devinée reste bloquée.

## Sans rien installer

Copie les six prompts de [PROMPTS.md](PROMPTS.md) dans un agent IA qui sait naviguer sur le web.

## Installer le skill

- **Claude Code** : copier `skills/trouver-stage-alternance-emploi` dans `~/.claude/skills/`.
- **Autre agent compatible avec les skills** : copier le même dossier dans son dossier de skills.
- **Agent de code sans skills** : ouvrir ce dépôt et demander « Lis `skills/trouver-stage-alternance-emploi/SKILL.md` et suis-le ».
- **Chat classique** : joindre les fichiers Markdown du skill et faire la même demande.

## Premier message

> Utilise le skill trouver-stage-alternance-emploi. Je cherche un stage de 8 semaines en génie électrique, d'avril à mai, à Lyon puis Grenoble. Commence par 5 entreprises, sans outil payant.

Pour une alternance, ajoute le diplôme, l'école et le rythme. Pour un emploi, ajoute le type de contrat et ton expérience.

## Contenu

| Dossier | Rôle |
|---|---|
| `agents/` | Consignes du pilote et des deux sous-agents |
| `workflows/` | Campagne, réponses et relances, veille |
| `references/` | Méthodes par type de contrat, grille de notation, choix des outils |
| `modeles/` | CRM vide à copier, avec une ligne fictive |
| `scripts/` | Contrôle des doublons et des mails, Python 3 sans dépendance |

Les workflows ne se programment pas seuls : la veille demande une tâche planifiée dans ton outil.

## Données personnelles

Ne publie jamais ton vrai CRM. Garde-le hors du dépôt, ou nomme-le `crm.local.csv` : ce nom est ignoré par git.

## Tester

```bash
python3 -m unittest discover -s tests
```

La suite : [AMELIORATIONS.md](AMELIORATIONS.md)

## Licence

[MIT](LICENSE) : gratuit, réutilisable et modifiable, y compris pour un usage commercial.
