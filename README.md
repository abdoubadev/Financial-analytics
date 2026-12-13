# Client financier Python — Financia

Application pédagogique de gestion et d'analyse financière, avec un backend **Python / FastAPI**, une base **MariaDB** et une interface web.

## Fonctionnalités

- Consultation, ajout, modification et suppression des sociétés.
- Recherche des sociétés par secteur d'activité.
- Consultation des bilans annuels et des cours boursiers, avec filtrage par période pour les cours.
- Calcul de la marge nette, de la liquidité, de l'endettement, du rendement et de la moyenne mobile.
- Tableau de bord web et démonstration en ligne de commande.

## Technologies

| Couche | Technologies |
| --- | --- |
| Backend et calculs | Python, FastAPI, Pydantic, Decimal |
| Données | MariaDB, SQL, PyMySQL |
| Interface | HTML, CSS, JavaScript, Bootstrap |
| Qualité logicielle | unittest, tests de valeurs limites, journal des tests |

> Les statistiques de langages GitHub sont centrées sur le code de programmation (Python et JavaScript). Les fichiers HTML et CSS de présentation restent disponibles dans le dépôt, mais ne sont pas comptabilisés dans cette barre.

## Organisation du projet

| Fichier ou dossier | Rôle |
| --- | --- |
| `main.py` | API REST et validation des requêtes |
| `depot.py`, `db.py`, `config.py` | Accès aux données et configuration |
| `modeles.py` | Modèles métier |
| `indicateurs.py` | Calcul des indicateurs financiers |
| `demo.py` | Démonstration en ligne de commande |
| `test_indicateurs.py` | Tests automatisés des calculs |
| `frontend/` | Interface web |
| `sql/` | Jeu de données de test et migration |
| [JOURNAL.md](JOURNAL.md) | Journal des tests et incidents |

## Installation locale

Prérequis : Python 3.10 ou supérieur, MariaDB et une base de données comportant les tables `societe`, `bilan_annuel` et `cours_bourse`. Le dépôt fournit un jeu de données et une migration, mais pas de script complet de création du schéma initial.

```bash
python -m venv .venv
```

Activer l'environnement virtuel avant d'installer les dépendances (`source .venv/bin/activate` sous Linux, `.venv\Scripts\Activate.ps1` sous PowerShell), puis exécuter :

```bash
python -m pip install -r requirements.txt
```

Copier `.env.example` vers `.env` et renseigner les paramètres MariaDB locaux. Ne jamais versionner les identifiants réels. Charger le jeu de données dans une base de test disposant déjà du schéma attendu.

Lancer ensuite l'API et l'interface dans deux terminaux :

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

```bash
python -m http.server 5500 --bind 127.0.0.1 --directory frontend
```

- Interface : http://127.0.0.1:5500
- Swagger : http://127.0.0.1:8000/docs
- Démonstration CLI : `python demo.py`

## Tests automatisés

```bash
python -m unittest discover -v
```

Les 15 tests unitaires couvrent les cinq indicateurs financiers, les résultats positifs et négatifs, la précision décimale, les divisions par zéro et les périodes invalides. Ils ne nécessitent pas de connexion à MariaDB.

## Sécurité et qualité

Le code inclut des requêtes SQL paramétrées, une validation Pydantic, des paramètres de connexion externalisés, des origines CORS locales et une gestion des erreurs API. Ces mesures ne constituent pas à elles seules une validation de sécurité complète. Ce projet de démonstration est destiné à un usage local, et non à une exposition publique en production.

## Auteur

Abdou BA — Télécommunications, développement Python, automatisation des tests et cybersécurité.
