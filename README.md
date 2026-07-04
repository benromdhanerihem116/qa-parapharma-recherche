# QA Audit – Fonctionnalité Recherche de Produits 

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-WebDriver-43B02A?logo=selenium&logoColor=white)
![TestRail](https://img.shields.io/badge/TestRail-Test%20Management-6B4FBB)
![ISTQB](https://img.shields.io/badge/Methodology-ISTQB-orange)
![GenAI](https://img.shields.io/badge/Assisted%20by-Claude-D97757?logo=anthropic&logoColor=white)

> 📌 Échantillon de travail — audit qualité (tests manuels + automatisation Selenium) de la fonctionnalité **Recherche de produits** du site e-commerce tunisien de parapharmacie.

Ce dépôt présente une comparaison entre approche classique (ISTQB) et approche assistée par IA générative (Claude) pour la conception de cas de test, réalisée dans le cadre du module **Test Logiciel** (Filière CI1 – Faculté des Sciences de Bizerte, Université de Carthage).

## 🎯 Objectifs

- Concevoir et exécuter des cas de test fonctionnels sur la recherche de produits (site réel en production)
- Rédiger des rapports de bugs au format ISTQB
- Automatiser les scénarios de non-régression avec Python + Selenium
- Comparer la couverture de test obtenue manuellement vs avec l'assistance d'une IA générative (Claude)

## 🗂️ Structure du dépôt

```
qa-parapharma-recherche/
├── README.md
├── requirements.txt
├── selenium_tests/
│   └── test_recherche_produits.py     # Suite de tests Selenium (11 cas)
└── docs/
    ├── cas_de_test.md                 # Détail des 11 cas de test 
    └── rapport_bugs.md                # Rapports de bugs au format ISTQB
```

## 🧪 Périmètre testé

| # | ID | Titre | Origine | Priorité |
|---|----|----|---------|----------|
| 1 | TC-SEARCH-01 | Recherche d'un produit existant | Manuel | Haute |
| 2 | TC-SEARCH-02 | Recherche d'un produit inexistant | Manuel | Haute |
| 3 | TC-SEARCH-03 | Champ de recherche vide | Manuel | Haute |
| 4 | TC-SEARCH-04 | Robustesse aux caractères spéciaux | Manuel | Moyenne |
| 5 | TC-SEARCH-05GenAI | Insensibilité à la casse | GenAI (Claude) | Haute |
| 6 | TC-SEARCH-06GenAI | Recherche par mot partiel (préfixe) | GenAI (Claude) | Moyenne |
| 7 | TC-SEARCH-07GenAI | Gestion des caractères accentués | GenAI (Claude) | Moyenne |
| 8 | TC-SEARCH-08GenAI | Robustesse saisie extrêmement longue | GenAI (Claude) | Basse |
| 9 | TC-SEARCH-09GenAI | Pagination des résultats | GenAI (Claude) | Moyenne |
| 10 | TC-SEARCH-10GenAI | Visibilité du champ au chargement | GenAI (Claude) | Haute |
| 11 | TC-SEARCH-11GenAI | Gestion des caractères arabes | GenAI (Claude) | Moyenne |

Détail complet : [`docs/cas_de_test.md`](docs/cas_de_test.md)

## 🐞 Bugs détectés

| ID | Titre | Gravité | Statut |
|----|-------|---------|--------|
| BUG-SEARCH-01 | Affichage produits par défaut au lieu du message d'absence de résultats (mot-clé inexistant) | Moyenne | Ouvert |
| BUG-SEARCH-02 | Soumission du champ vide affiche tout le catalogue au lieu de bloquer/avertir | Moyenne | Ouvert |
| BUG-SEARCH-03GenAI | Le moteur de recherche ne retourne aucun résultat pour une requête en arabe | Haute | Ouvert |

Détail complet (format ISTQB) : [`docs/rapport_bugs.md`](docs/rapport_bugs.md)

## 🤖 Approche GenAI (Claude)

Claude a été utilisé pour :
- générer des cas de test complémentaires (edge cases non couverts par les tests manuels : casse, accents, arabe, pagination, saisie longue)
- générer le script Selenium correspondant
- rédiger les rapports de bugs au format professionnel

**Résultat de la comparaison Run 1 (manuel) vs Run 2 (GenAI) :**

| | Run 1 (manuel) | Run 2 (GenAI) |
|---|---|---|
| Total cas de test | 4 | 11 |
| Passed | 2 | 6 |
| Failed | 2 | 5 |
| Bugs détectés | 2 | 3 (dont 1 nouveau critique) |
| Temps de rédaction | ~40 min | ~20 min |

**Limites observées :** Claude ne connaît pas l'implémentation réelle du site — certains cas générés (2/11) ont donné un statut Failed non pas à cause d'un bug réel mais parce que le comportement attendu supposé par l'IA ne correspondait pas au comportement réel du site. Une vérification humaine reste indispensable avant intégration dans TestRail.

## ⚙️ Installation & exécution

```bash
pip install -r requirements.txt
# Télécharger le ChromeDriver correspondant à votre version de Chrome
python -m unittest selenium_tests/test_recherche_produits.py -v
```

## 🛠️ Stack

- **Tests manuels** : TestRail, méthodologie ISTQB
- **Automatisation** : Python, Selenium WebDriver
- **Assistance GenAI** : Claude

## 👤 Auteure

**Rihem Ben Romdhane**

* **LinkedIn:** [linkedin.com/in/rihem-ben-romdhane](https://www.linkedin.com/in/rihem-ben-romdhane/)
* **Email:** benromdhanerihem7@gmail.com
---
*Projet réalisé dans le cadre du module Test Logiciel — Avril 2026.*
