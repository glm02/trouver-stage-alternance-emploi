# Workflow : campagne

```mermaid
flowchart TD
    U["Utilisateur : critères"] --> P["Pilote"]
    P -->|"mission"| R["Recherche contacts"]
    R -->|"pistes et sources"| P
    P --> V{"Mail publié ou vérifié ?"}
    V -->|"Non"| B["Piste bloquée"]
    V -->|"Oui"| D["Lettre et brouillon"]
    D --> H{"Relecture humaine"}
    H -->|"Corriger"| D
    H -->|"Envoi par l'utilisateur"| C["Mise à jour CRM"]
    B --> C
```

1. **Pilote** : lit les critères et les entreprises déjà contactées dans le CRM.
2. **Recherche contacts** : renvoie des pistes sourcées, une zone par mission.
3. **Pilote** : contrôle les pistes et écarte les doublons.
4. **Agent CRM** : ajoute les pistes, avec `a_trier` ou `bloque`.
5. **Pilote** : prépare une lettre et un mail par piste valide. Il cite un fait vérifié sur l'entreprise et n'utilise que le CV fourni.
6. **Agent CRM** : passe la piste à `brouillon`.
7. **Utilisateur** : relit, corrige et envoie.
8. **Agent CRM** : passe à `envoye` avec la date, seulement après confirmation de l'envoi.

Commencer par 5 à 10 candidatures. Vérifier la qualité avant d'augmenter.
