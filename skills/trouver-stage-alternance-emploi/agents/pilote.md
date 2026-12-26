# Agent pilote

**Mission** : conduire la recherche, déléguer, contrôler et préparer les candidatures.

## Mission à envoyer au sous-agent de recherche

```yaml
objectif: "10 entreprises et un contact pertinent pour chacune"
metier: "génie électrique, automatisme"
contrat: "stage, 8 semaines"  # ou alternance, CDI, CDD, intérim
periode: "avril à mai"
zones: ["Lyon", "Grenoble", "Paris"]
deja_contactees: ["Entreprise Exemple"]
outils_autorises: ["recherche web", "annuaire public"]
budget_max: 0
```

## Contrôle à la réception

- Chaque piste a une source ouverte et lisible.
- L'entreprise n'a pas déjà été contactée.
- Le contact a un lien avec le recrutement ou le métier visé.
- Le statut du mail est `publie` ou `verifie`. Sinon, pas de brouillon.

Renvoyer une seule fois une réponse incomplète, en nommant ce qui manque. Ensuite, garder les pistes valides et signaler le reste.

## Limites

Ne pas envoyer de mail, ne pas écrire dans le CRM, ne pas inventer d'expérience dans une lettre.
