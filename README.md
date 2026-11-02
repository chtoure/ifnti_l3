# 🎓 Système de Gestion Scolaire & Génération d'États (IFNTI)

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.x-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Django REST Framework](https://img.shields.io/badge/DRF-API_REST-red?style=for-the-badge&logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Docker_Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![LaTeX](https://img.shields.io/badge/PDF_Engine-LaTeX_%2B_Jinja2-008080?style=for-the-badge&logo=latex&logoColor=white)](https://www.latex-project.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

> **Application web complète de scolarité, de gestion des notes et de génération dynamique de documents académiques officiels (PDF compilés en LaTeX)**, développée pour l'**Institut de Formation aux Normes et Technologies de l'Informatique (IFNTI)**. Ce système combine une interface web Django, une API REST (DRF), une persistance PostgreSQL conteneurisée avec Docker et un moteur de rendu LaTeX pour l'édition des listes et relevés.

---

## 📌 Sommaire

- [Vue d'Ensemble & Contexte](#-vue-densemble--contexte)
- [Fonctionnalités Clés & Réalisations](#-fonctionnalités-clés--réalisations)
- [Architecture & Modélisation des Données](#-architecture--modélisation-des-données)
- [Moteur d'Édition PDF via LaTeX](#-moteur-dédition-pdf-via-latex)
- [Conteneurisation Docker & Déploiement](#-conteneurisation-docker--déploiement)
- [API REST (DRF)](#-api-rest-drf)
- [Structure Réelle du Dépôt](#-structure-réelle-du-dépôt)
- [Installation & Démarrage Rapide](#-installation--démarrage-rapide)
- [Auteur](#-auteur)

---

## 🏛️ Vue d'Ensemble & Contexte

Dans le cadre du projet académique mené pour l'**IFNTI** (Sokodé, Togo), l'enjeu était de remplacer le traitement manuel des listes d'étudiants et des notes par une application sécurisée, capable :
1. D'automatiser la création et le suivi des **élèves**, des **enseignants**, des **matières** et des **niveaux d'études**.
2. De **générer automatiquement un identifiant unique (matricule)** selon des règles métier strictes.
3. De garantir la saisie et le contrôle des notes (bornées entre 0.0 et 20.0).
4. D'éditer des listes et états officiels impeccablement mis en page au format **PDF haute fidélité via un moteur de templating LaTeX**.

---

## ✨ Fonctionnalités Clés & Réalisations

### 1. 🆔 Algorithme de Génération Automatique des Matricules
Le système intègre dans le modèle `Eleve` une méthode métier `generer_matricule()` qui compose automatiquement l'identifiant unique à partir de l'état civil :
- 2 premières lettres du **Nom** (en majuscules)
- 2 premières lettres du **Prénom** (en majuscules)
- Code **Sexe** (`M` / `F`)
- 2 derniers chiffres de l'**année de naissance**  
*Exemple :* `TOURE Chabane`, Homme né en 2002 $\rightarrow$ Matricule : `TOCHM02`.

### 2. 📚 Association Automatisée des Matières par Niveau
À la création d'un élève rattaché à un `Niveau` (ex. Licence 1, Licence 2), le système injecte automatiquement l'ensemble des matières associées au programme grâce à la relation `ManyToManyField` et à la surcharge de la méthode `save()`.

### 3. 📝 Saisie et Contrôle des Notes
- Validation stricte des notes au niveau ORM (`MinValueValidator(0.0)`, `MaxValueValidator(20.0)`).
- Formulaires ergonomiques de saisie et de mise à jour des notes par élève et par matière.

### 4. 📄 Génération Dynamique d'États PDF (Moteur LaTeX)
Intégration d'un module dédié (`Templating_ifnti`) couplé à Jinja2 et au compilateur LaTeX :
- **Listes d'élèves globales :** Génération instantanée du fichier `liste_eleves.pdf`.
- **Listes d'élèves par niveau :** Filtrage et extraction instantanée par promotion.
- **Feuilles de notes par matière :** Production de fiches d'émargement et d'évaluation avec tableau structuré.

### 5. 🔌 API REST Intégrée (Django REST Framework)
L'application `api_note` fournit des endpoints JSON sérialisés (`serializers.py`, `views.py`) pour exposer les données scolaires aux clients externes ou applications mobiles.

---

## 📐 Architecture & Modélisation des Données

Le modèle de données repose sur l'héritage de classes pour factoriser les données d'état civil :

```mermaid
erDiagram
    PERSONNE ||--|| ELEVE : "hérite de"
    PERSONNE ||--|| ENSEIGNANT : "hérite de"
    NIVEAU ||--o{ ELEVE : "regroupe"
    NIVEAU }o--o{ MATIERE : "contient"
    ELEVE }o--o{ MATIERE : "suit"
    ENSEIGNANT ||--o{ MATIERE : "dispense"
    ELEVE ||--o{ NOTE : "reçoit"
    MATIERE ||--o{ NOTE : "concerne"

    PERSONNE {
        string nom
        string prenom
        string sexe "M / F"
        date date_naissance
        string contact
    }

    ELEVE {
        bigint id PK
        string matricule UK "Généré auto"
        int niveau_id FK
    }

    MATIERE {
        int id PK
        string nom
    }

    NOTE {
        int id PK
        float valeur "Entre 0.0 et 20.0"
        int eleve_id FK
        int matiere_id FK
    }
```

---

## 🖨️ Moteur d'Édition PDF via LaTeX

Pour garantir une mise en page d'une précision typographique conforme aux exigences académiques, le projet n'utilise pas de simples convertisseurs HTML-to-PDF, mais compile directement des gabarits **LaTeX (`.tex`)** :

```text
[Données Django ORM] ──> [Gabarit .tex (Jinja2)] ──> [Compilateur LaTeX (pdflatex)] ──> [Flux FileResponse (PDF)]
```

* **Templates gérés :**
  - `ifnti/liste_eleves.tex` : Tableau d'émargement et fiches administratives.
  - `ifnti/liste_eleves_notes.tex` : Grille officielle des notes par matière.

---

## 🐳 Conteneurisation Docker & Déploiement

Le projet est livré avec un environnement conteneurisé prêt pour la production via **Docker** et **Docker Compose** :

- **Service Web (`gesco`) :** Image basée sur Python / Gunicorn, gérant les migrations et l'exécution de l'application Django.
- **Service Base de Données (`postgres_db`) :** Conteneur PostgreSQL (`gestion_ecole`) avec persistance des données.

```yaml
services:
  gesco:
    build: .
    command: bash -c "python3 manage.py makemigrations && python3 manage.py migrate && python3 manage.py runserver 0.0.0.0:8000"
    depends_on:
      - postgres_db
    ports:
      - "8000:8000"

  postgres_db:
    image: postgres
    container_name: postgres_cont
    environment:
      - POSTGRES_DB=gestion_ecole
      - POSTGRES_USER=toure
      - POSTGRES_PASSWORD=toure
```

---

## 📂 Structure Réelle du Dépôt

```text
gestion_ecole/
├── docker-compose.yml              # Orchestration multi-conteneurs (App + PostgreSQL)
├── Dockerfile                      # Image applicative Python / Django
├── requirements.txt                # Dépendances (Django, DRF, Jinja2, psycopg2, latex)
├── manage.py                       # Point d'entrée Django
├── ifnti/                          # Gabarits LaTeX (.tex) pour les états scolaires
│   ├── liste_eleves.tex
│   └── liste_eleves_notes.tex
├── Templating_ifnti/               # Contrôleur d'injection Jinja2 & compilation LaTeX
│   ├── controlleur.py
│   └── Controlleur_note.py
├── notes/                          # Application principale (Scolarité & Notes)
│   ├── models/                     # Modèles modulaires (Eleve, Enseignant, Matiere, Note)
│   ├── views/                      # Vues spécialisées (eleve, enseignant, note, etats)
│   ├── forms/                      # Formulaires de saisie Django
│   └── urls.py                     # Routes web (/eleves/, /add_notes/, /readpdf/)
└── api_note/                       # API REST Django REST Framework
    ├── serializers.py              # Sérialisation des modèles
    ├── views.py                    # Vues d'API (JSON endpoints)
    └── urls.py                     # Routes d'API
```

---

## 🚀 Installation & Démarrage Rapide

### Option A : Démarrage avec Docker (Recommandé)

1. **Cloner le projet :**
   ```bash
   git clone https://github.com/chtoure/gestion_ecole.git
   cd gestion_ecole
   ```

2. **Lancer la pile complète (App + BDD PostgreSQL) :**
   ```bash
   docker-compose up --build
   ```
   L'application est directement accessible sur `http://localhost:8000`.

---

### Option B : Installation Locale

1. **Créer un environnement virtuel :**
   ```bash
   python -m venv env
   # Windows :
   .\env\Scripts\activate
   # Linux/macOS :
   source env/bin/activate
   ```

2. **Installer les dépendances :**
   ```bash
   pip install -r requirements.txt
   ```

3. **Prérequis système pour LaTeX (pour les exports PDF) :**
   - Ubuntu/Debian : `sudo apt-get install texlive-latex-base texlive-latex-extra`
   - Windows : Installer [MiKTeX](https://miktex.org/) ou TeX Live.

4. **Lancer les migrations et le serveur :**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver
   ```

---

## 👨‍💻 Auteur

**Chabane TOURE**  
*Développeur Full-Stack | Ingénieur Logiciel*  
- **GitHub :** [@chtoure](https://github.com/chtoure)  
- **Dépôt :** [github.com/chtoure/gestion_ecole](https://github.com/chtoure/gestion_ecole)

---
*Développé pour l'Institut de Formation aux Normes et Technologies de l'Informatique (IFNTI).*
