# Cas de test — Fonctionnalité Recherche de Produits

Outil de suivi : TestRail

---

## Partie 1 — Tests classiques (ISTQB)

### TC-SEARCH-01 — Recherche d'un produit existant
- **Précondition** : Utilisateur sur la page d'accueil du site.
- **Étapes** : 1) Accéder au champ de recherche. 2) Saisir un mot-clé valide. 3) Cliquer sur "Rechercher".
- **Résultat attendu** : Liste de produits contenant le terme recherché affichée.
- **Résultat obtenu** : Affichage d'une liste de produits correspondants.
- **Priorité** : Haute — **Statut** : Passed

### TC-SEARCH-02 — Recherche d'un produit inexistant
- **Précondition** : Utilisateur sur la page d'accueil du site.
- **Étapes** : 1) Accéder au champ de recherche. 2) Saisir un mot-clé inexistant. 3) Cliquer sur "Rechercher".
- **Résultat attendu** : Message "Aucun produit ne correspond à votre sélection."
- **Résultat obtenu** : Le site affiche une liste de produits par défaut sans message d'erreur.
- **Priorité** : Haute — **Statut** : Failed — **Bug lié** : BUG-SEARCH-01

### TC-SEARCH-03 — Champ de recherche vide
- **Précondition** : Utilisateur sur la page d'accueil du site.
- **Étapes** : 1) Laisser le champ vide. 2) Cliquer sur "Rechercher".
- **Résultat attendu** : Message "Aucun produit ne correspond à votre sélection."
- **Résultat obtenu** : Le site soumet la recherche vide (`?s=&post_type=product`) et affiche tout le catalogue.
- **Priorité** : Haute — **Statut** : Failed — **Bug lié** : BUG-SEARCH-02

### TC-SEARCH-04 — Robustesse face aux caractères spéciaux
- **Précondition** : Utilisateur sur la page d'accueil du site.
- **Étapes** : 1) Saisir des caractères spéciaux. 2) Cliquer sur "Rechercher".
- **Résultat attendu / obtenu** : Message "Aucun produit ne correspond à votre sélection."
- **Priorité** : Moyenne — **Statut** : Passed

---

## Partie 2 — Cas générés avec assistance GenAI (Claude)

Prompt utilisé : *"Génère des cas de test fonctionnels pour la fonctionnalité Recherche de produits d'un site e-commerce de parapharmacie tunisien."

### TC-SEARCH-05GenAI — Insensibilité à la casse
- **Étapes** : Rechercher "biberon" puis "BIBERON", comparer le nombre de résultats.
- **Résultat attendu** : Même nombre de résultats dans les deux cas.
- **Priorité** : Haute — **Statut** : Passed

### TC-SEARCH-06GenAI — Recherche par mot partiel (préfixe)
- **Étapes** : Saisir "bibe" (préfixe de "biberon").
- **Résultat attendu** : Affichage de produits contenant "bibe" ou termes associés.
- **Priorité** : Moyenne — **Statut** : Passed

### TC-SEARCH-07GenAI — Gestion des caractères accentués
- **Étapes** : Saisir "crème".
- **Résultat attendu** : Affichage de produits contenant "crème".
- **Priorité** : Moyenne — **Statut** : Passed

### TC-SEARCH-08GenAI — Robustesse à une saisie extrêmement longue
- **Étapes** : Saisir une chaîne de 10 caractères répétitifs.
- **Résultat attendu** : Message d'absence de résultats ou saisie tronquée, aucune erreur serveur (500).
- **Priorité** : Basse — **Statut** : Passed

### TC-SEARCH-09GenAI — Pagination des résultats
- **Précondition** : Le site retourne plus de 12 résultats pour le terme recherché.
- **Étapes** : Rechercher "crème", vérifier la présence de pagination, cliquer "Page 2".
- **Résultat attendu** : Page 2 affiche de nouveaux produits cohérents.
- **Priorité** : Moyenne — **Statut** : Passed

### TC-SEARCH-10GenAI — Visibilité du champ de recherche au chargement
- **Étapes** : Accéder au site, observer sans interaction.
- **Résultat attendu** : Champ de recherche visible et accessible sans action préalable.
- **Priorité** : Haute — **Statut** : Passed

### TC-SEARCH-11GenAI — Gestion des caractères arabes
- **Étapes** : Saisir "كريم مرطب" (crème hydratante en arabe).
- **Résultat attendu** : Affichage des produits correspondants.
- **Résultat obtenu** : Aucun résultat retourné malgré l'existence de produits correspondants.
- **Priorité** : Moyenne — **Statut** : Failed — **Bug lié** : BUG-SEARCH-03GenAI



---

## Bilan comparatif Run 1 (manuel) vs Run 2 (GenAI)

| | Run 1 | Run 2 |
|---|---|---|
| Total cas | 4 | 11 |
| Passed | 2 | 6 |
| Failed | 2 | 5 |
| Bugs détectés | 2 | 3 (1 nouveau : support arabe) |
| Temps de rédaction | ~40 min | ~20 min |

**Constat** : 7 cas sur 11 générés par Claude étaient nouveaux et pertinents (casse, accents, arabe, pagination, longue saisie). 2 cas ont échoué en exécution parce que Claude ne connaissait pas le comportement réel du site — nécessitant une vérification humaine systématique avant intégration dans TestRail.
