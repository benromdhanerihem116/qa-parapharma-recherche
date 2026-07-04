# Rapports de bugs — Fonctionnalité Recherche de Produits (ISTQB)

---

## BUG-SEARCH-01 — Affichage de produits par défaut au lieu du message d'absence de résultats

- **Titre** : Affichage de produits par défaut au lieu du message d'absence de résultats pour un mot-clé inexistant
- **TC lié** : TC-SEARCH-02
- **Préconditions** : Utilisateur sur la page d'accueil.
- **Étapes de reproduction** :
  1. Accéder au champ de recherche
  2. Saisir un terme inexistant ("voiture", "arbre" ou "carnet")
  3. Cliquer sur l'icône de recherche ou appuyer sur Entrée
  4. Observer la liste des résultats affichée
- **Résultat attendu** : Affichage du message "Aucun produit ne correspond à votre sélection."
- **Résultat obtenu** : Le site affiche une liste de produits par défaut (catalogue général) sans aucun message d'avertissement.
- **Impact métier** : Moyenne — le site reste fonctionnel, mais l'affichage de résultats non pertinents nuit à la crédibilité de la recherche et à l'expérience utilisateur.
- **Gravité** : Moyenne
- **Priorité** : Haute (la recherche étant essentielle en e-commerce, cette anomalie doit être corrigée rapidement pour préserver la crédibilité du site et le taux de conversion)


---

## BUG-SEARCH-02 — Affichage du catalogue complet lors d'une soumission du champ de recherche vide

- **Titre** : Affichage du catalogue complet lors d'une soumission du champ de recherche vide
- **TC lié** : TC-SEARCH-03
- **Préconditions** : Utilisateur sur la page d'accueil du site.
- **Étapes de reproduction** :
  1. Accéder au champ de recherche
  2. Ne saisir aucun texte (champ vide)
  3. Cliquer sur l'icône de recherche ou appuyer sur Entrée
- **Résultat attendu** : Le site bloque la soumission et affiche un message d'avertissement : "Veuillez entrer un terme de recherche."
- **Résultat obtenu** : Le site soumet la recherche vide (URL : `?s=&post_type=product`) et affiche l'intégralité du catalogue produits.
- **Impact métier** : Moyenne — la navigation n'est pas bloquée, mais afficher l'intégralité du catalogue lors d'une recherche vide constitue un comportement inattendu et une mauvaise pratique UX, en plus de risquer de surcharger inutilement le serveur.
- **Gravité** : Moyenne
- **Priorité** : Haute (la correction est urgente, car le manque de validation de la saisie risque de surcharger inutilement le serveur et de dégrader les performances du site)


---

## BUG-SEARCH-03GenAI — Le moteur de recherche ne retourne aucun résultat pour une requête en arabe

- **Titre** : Le moteur de recherche ne retourne aucun résultat pour une recherche en arabe (« كريم مرطب ») malgré l'existence de produits correspondants dans le catalogue
- **TC lié** : TC-SEARCH-11GenAI
- **Préconditions** : Ouvrir un navigateur et accéder au site.
- **Étapes de reproduction** :
  1. Accéder au champ de recherche
  2. Saisir « كريم مرطب » (Crème hydratante en arabe)
  3. Cliquer sur l'icône de recherche ou appuyer sur Entrée
- **Résultat attendu** : En cas de présence de produits correspondants, le moteur doit lister les produits liés au terme saisi, sinon un message d'erreur clair doit s'afficher.
- **Résultat obtenu** : Le titre s'affiche correctement (« Résultats de recherche : كريم مرطب »), mais le moteur de recherche renvoie le message d'erreur « Aucun produit ne correspond à votre sélection ». Ce comportement est anormal puisque des crèmes hydratantes existent bien dans le catalogue.
- **Impact métier** : Haute — le bug bloque l'accès aux produits pour tous les utilisateurs arabophones. Le site cible le marché tunisien (bilingue FR/AR), ce qui rend cette limitation particulièrement impactante commercialement.
- **Gravité** : Haute
- **Priorité** : Haute (à corriger avant la prochaine release ; la non-prise en charge de l'arabe représente une perte commerciale significative pour un site de parapharmacie tunisien)




