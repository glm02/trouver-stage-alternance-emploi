# Choisir les outils

Chaque besoin peut être couvert par un autre outil. Vérifier les tarifs, les droits d'accès et les conditions d'utilisation au moment de l'installation.

| Besoin | Outils du projet d'origine | Remplacement possible |
|---|---|---|
| Lire et chercher sur le web | Firecrawl | Recherche web ou navigateur de l'IA |
| Données LinkedIn | Monid | Recherche manuelle par l'utilisateur (conseillé) |
| Contacts professionnels | Apollo | Page équipe ou recrutement de l'entreprise |
| Vérifier un mail | Hunter, outils du catalogue treg | Autre vérificateur, ou adresse publiée |
| Vérifier une entreprise | Annuaire des entreprises | Registre officiel du pays |
| CRM | Google Sheet, Notion | Airtable, CSV |
| Brouillons | Outlook | Gmail, ou fichier texte à copier |

**LinkedIn** : ses règles interdisent les bots et le compte peut être restreint. Par défaut, ne pas automatiser et demander à l'utilisateur de chercher lui-même.

**Vérification de mail** : certains domaines acceptent toutes les adresses. Un résultat « accepte tout » ne prouve rien : garder le statut `devine`.

## Ordre conseillé

1. Site de l'entreprise et annuaire public.
2. Lecture web pour extraire les pages utiles.
3. Données LinkedIn ou base de contacts, si nécessaire.
4. Vérification du mail retenu, en dernier, pour limiter les coûts.

Donner au connecteur mail le droit de lire et de créer des brouillons, sans droit d'envoi si le service le permet. Garder les clés dans les secrets de l'outil, jamais dans une consigne ou le dépôt.
