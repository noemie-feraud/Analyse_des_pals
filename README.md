# Analyse des Pals — Projet Palworld

Ce projet est une étude de données. Il consiste à analyser le bestiaire du jeu **Palworld** (138 créatures appelées *Pals*) pour orienter les choix stratégiques d'un joueur : capture, combat, gestion du campement.

---

## Contexte du projet

Palworld, sorti en janvier 2024 par le studio Pocket Pair, est un jeu de survie et de crafting en monde ouvert. Le joueur capture et fait évoluer des créatures (les Pals) pour combattre, construire et développer son campement.

Chaque Pal a un grand nombre de caractéristiques (points de vie, attaque, défense, compétences de travail, élément, taille, etc.). Avec autant de variables, il devient difficile pour un joueur de choisir intelligemment quel Pal capturer en priorité. C'est la problématique à laquelle ce projet tente de répondre :

> *Quels Pals capturer, élever et envoyer au combat selon les objectifs du joueur ?*

---

## Données utilisées

Le dataset provient du datamining du jeu Palworld et a été récupéré au format CSV. Il contient **6 fichiers** correspondant à 6 tables :

| Fichier | Contenu |
|---|---|
| `combat-attribute.csv` | Statistiques de combat des Pals (HP, attaques, défense, etc.) |
| `job-skill.csv` | Compétences de travail au campement (transport, artisanat, etc.) |
| `hidden-attribute.csv` | Attributs cachés (probabilité de capture, durée de vie, etc.) |
| `refresh-area.csv` | Zones et niveaux d'apparition des Pals |
| `ordinary-boss-attribute.csv` | Statistiques des boss ordinaires |
| `tower-boss-attribute.csv` | Statistiques des boss de tour |

Ces données ne contiennent **aucune information personnelle** : elles décrivent uniquement les créatures fictives du jeu. Le projet n'est donc pas concerné par le RGPD. Les identifiants de connexion à la base sont tout de même stockés dans un fichier `.env` non versionné, pour respecter les bonnes pratiques de sécurité.

---

## Stack technique

- **Python 3** : analyse des données et création de l'application
- **MySQL** : base de données relationnelle pour stocker les tables nettoyées
- **Pandas** : manipulation des données
- **SQLAlchemy** + **mysql-connector-python** : connexion entre Python et MySQL
- **Matplotlib** et **Seaborn** : visualisations dans le notebook
- **Streamlit** : interface web interactive (Palstream)
- **Jupyter Notebook** : pour la phase d'analyse exploratoire

---

## Installation et lancement

### 1. Cloner le projet

```bash
git clone https://github.com/votre-utilisateur/Analyse_des_pals.git
cd pals-analysis
```

### 2. Créer un environnement virtuel et installer les dépendances

```bash
python -m venv .venv
.venv\Scripts\activate    # Windows
pip install -r requirements.txt
```

### 3. Configurer la base de données

Créer un fichier `.env` à la racine avec les identifiants MySQL :

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=votre_mot_de_passe
DB_NAME=palworld_database
```

Puis exécuter les scripts SQL dans l'ordre :

```bash
mysql -u root -p < sql/01_create_database.sql
mysql -u root -p palworld_database < sql/02_create_tables.sql
mysql -u root -p palworld_database < sql/03_import_data.sql
```

### 4. Lancer le notebook d'analyse

```bash
jupyter notebook palworld_analysis.ipynb
```

### 5. Lancer l'application Streamlit

```bash
streamlit run app.py
```

---

## Structure du projet

pals-analysis/
├── data/                      # Fichiers CSV originaux
├── sql/                       # Scripts SQL de création et import
├── images/                    # Captures d'écran utilisées dans le notebook
├── palworld_analysis.ipynb    # Notebook principal d'analyse
├── app.py                     # Application Streamlit Palstream
├── requirements.txt           # Dépendances Python
├── .env                       # Variables d'environnement (non versionné)
├── .gitignore                 # Fichiers à ignorer par Git
└── README.md                  # Ce fichier

---

## Démarche d'analyse

L'analyse suit les 6 étapes demandées dans le sujet :

1. **Exploration initiale du dataset** : prise de notes sur les structures, types de données, anomalies (valeurs manquantes, formats incohérents, doublons, redondances).

2. **Installation de MySQL** et création de la base 
   `palworld_database`.

3. **Création de la base** et importation des 6 tables originales.

4. **Création des 6 tables** dans la base avec les noms imposés par le sujet.

5. **Nettoyage approfondi** :
   - Suppression des lignes parasites et des colonnes vides
   - Renommage des colonnes pour la lisibilité
   - Typage correct de chaque colonne (INT, BOOLEAN, TEXT)
   - Conversion des pourcentages texte en entiers
   - Décomposition des intervalles (par exemple `105-106` en `min` et `max`)
   - Uniformisation des tailles entre les tables
   - Création d'un identifiant unique `pal_id` pour distinguer les variantes (Jolthog vs Jolthog Cryst par exemple)
   - Suppression des tables brutes devenues redondantes après restructuration

6. **Analyse exploratoire** : réponse aux 23 questions du sujet (a à w) avec des requêtes SQL et des visualisations Python, plus 3 analyses complémentaires (performance par élément, identification des "pépites", profils combat/travail).

L'ensemble des étapes, requêtes et observations est documenté dans `palworld_analysis.ipynb`.

---

## Application Palstream

Palstream est une application Streamlit conçue pour rendre les analyses accessibles à un joueur. Elle est organisée en 5 pages :

| Page | Contenu |
|---|---|
| **Accueil** | Présentation du projet et chiffres clés du dataset |
| **Explorer un Pal** | Fiche complète d'un Pal au choix, comparée à la moyenne |
| **Comparer des Pals** | Mise en regard de 2 à 4 Pals pour départager des candidats |
| **Top des Pals** | Classements filtrables par critère, taille et rareté |
| **Analyses clés** | Trois analyses transversales : performance par élément, pépites accessibles, profils complets |

Seuls les graphiques et visuels les plus pertinents à la problématique du joueur ont été retenus, conformément à la consigne du sujet.

---

## Choix techniques notables

Quelques décisions importantes prises pendant le projet :

- **Décomposition des tables complexes** : trois des tables originales (`refresh-area`, `ordinary-boss-attribute`, `tower-boss-attribute`) contenaient plusieurs sous-tableaux mélangés. Pour respecter la consigne *"pas de redondances"*, on a restructuré ces données en tables plus petites et plus explicites. Les noms imposés par le sujet sont conservés autant que possible.

- **Identifiants uniques** : la colonne `id` originale est partagée entre certains Pals et leurs variantes (Jolthog et Jolthog Cryst ont le même `id`). On a créé une colonne `pal_id` unique par Pal pour permettre des jointures propres entre les tables.

- **Valeurs `NULL` plutôt que valeurs par défaut** : pour les attributs non applicables (par exemple `riding_sprint_speed` pour un Pal non montable), on utilise `NULL` plutôt que `-1` ou `0`. Les fonctions d'agrégation SQL (`AVG`, `MIN`, `MAX`) ignorent automatiquement les `NULL`, ce qui évite de fausser les calculs.

- **Pas de modification de la casse des noms** : certains noms originaux sont en minuscules (`lily queen`, `quicksand snake`) et d'autres en majuscules. On a choisi de ne pas uniformiser pour ne pas risquer de dénaturer les noms exotiques.

---

## Conclusion

Ce projet a permis de transformer un dataset brut et désordonné en une base relationnelle propre et exploitable, puis d'en extraire des informations stratégiques utiles pour un joueur de Palworld.

Les principales conclusions de l'analyse sont les suivantes :

- La **puissance** des Pals est fortement liée à leur **rareté** : les Pals de rareté élevée ont en moyenne des stats de combat meilleures. Mais quelques exceptions existent (les "pépites" comme Incineram ou Fenglope) qui offrent un bon ratio puissance/rareté.

- La **taille** influence la puissance : les Pals XL ont plus de HP et d'attaque, mais leur support est en retrait.

- Le **type élémentaire** a un impact : les Pals de type Dragon dominent au combat en moyenne.

- Les **compétences de travail** sont **spécialisées** : aucun Pal n'est bon dans toutes les tâches. Quelques Pals (Anubis, Lyleen) combinent puissance au combat et utilité au campement.
  
- Pour les **boss**, les paires (boss + PNJ) sont nettement plus puissantes que les boss solos, ce qui est dû à l'addition des stats du boss et du partenaire.

L'application Palstream rend ces résultats accessibles à un joueur de manière interactive, en lui permettant de naviguer dans les classements et de comparer les Pals selon ses propres critères.

---

## Auteurs

Projet réalisé par **Assmine AHAMADA** et **Noémie FERAUD** 