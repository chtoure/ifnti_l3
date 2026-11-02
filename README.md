# 🎓 Academic Management System — Système de Gestion Académique & Notes (IFNTI)

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.2_LTS-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Security](https://img.shields.io/badge/Access_Control-RBAC_Strict-critical?style=for-the-badge)]()
[![System](https://img.shields.io/badge/Norme-LMD_Compliant-blue?style=for-the-badge)]()
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

> **Application web centralisée de gestion des parcours académiques, des évaluations et de calcul automatique des moyennes pondérées**, conçue et développée pour l'**Institut de Formation aux Normes et Technologies de l'Informatique (IFNTI)**. Ce système remplace les flux de saisie manuelle sur tableurs par un moteur robuste garantissant l'intégrité des notes, le respect des coefficients et un contrôle d'accès strict par profil.

---

## 📌 Sommaire

- [Contexte & Problématique](#-contexte--problématique)
- [Fonctionnalités Clés](#-fonctionnalités-clés)
- [Contrôle d'Accès & Matrice des Droits (RBAC)](#-contrôle-daccès--matrice-des-droits-rbac)
- [Moteur de Calcul des Moyennes & Logique LMD](#-moteur-de-calcul-des-moyennes--logique-lmd)
- [Modèle de Données & Schéma Relationnel](#-modèle-de-données--schéma-relationnel)
- [Structure du Projet Django](#-structure-du-projet-django)
- [Installation & Démarrage Local](#-installation--démarrage-local)
- [Auteur & Références](#-auteur--références)

---

## 🏛️ Contexte & Problématique

L'**IFNTI** (Institut de Formation aux Normes et Technologies de l'Informatique, Sokodé — Togo) est un établissement d'enseignement supérieur formant des informaticiens de haut niveau selon le système Licence-Master-Doctorat (LMD).

### Les Défis Identifiés
Avant l'implémentation de la solution, la gestion des notes reposait sur des fichiers Excel décentralisés, soulevant plusieurs risques majeurs :
- ⚠️ **Erreurs humaines de calcul :** Formules de pondération altérées, mauvaise prise en compte des coefficients et des crédits d'évaluation.
- 🔓 **Failles d'intégrité :** Absence de traçabilité sur qui modifie une note et absence de verrouillage après délibération du jury.
- ⏳ **Lenteur administrative :** Délais importants pour compiler les moyennes semestrielles et éditer les bulletins officiels.

### La Solution Développée
Une plateforme sécurisée sous **Django / PostgreSQL** permettant aux enseignants de saisir leurs notes dans un cadre délimité, automatisant l'intégralité des calculs de moyennes et délivrant instantanément les procès-verbaux (PV) et relevés de notes.

---

## ✨ Fonctionnalités Clés

### 1. 🧮 Moteur de Calcul Automatisé des Notes
- **Calcul instantané des moyennes de matière :** Prise en compte paramétrable des devoirs continus (30% ou 40%) et des examens finaux (60% ou 70%).
- **Pondération par Unité d'Enseignement (UE) :** Calcul de la moyenne générale semestrielle pondérée par les coefficients et crédits ECTS / LMD.
- **Gestion des sessions de rattrapage :** Remplacement automatique de la note initiale si la note de rattrapage est supérieure, selon les règles délibérées.
- **Règles de validation & Décision :** Attribution automatique des statuts (*Validé*, *Validé par compensation*, *Ajourné*) et des mentions (*Passable*, *Assez Bien*, *Bien*, *Très Bien*).

### 2. 🔐 Sécurité & Étanchéité des Rôles
- Authentification renforcée sous Django avec modèle utilisateur personnalisé (`CustomUser`).
- **Verrouillage post-délibération :** Clôture des saisies par l'administration, rendant les notes non modifiables une fois validées par le jury.
- Journal d'audit : Enregistrement de l'auteur et de la date de chaque création ou modification de note.

### 3. 📄 Édition des Bulletins & Exports
- **Relevés de notes officiels :** Génération de bulletins structurés affichant les notes par UE, coefficients, rangs de classe et décisions du jury.
- **Export des Procès-Verbaux (PV) :** Extraction tabulaire (CSV / Excel) pour les commissions pédagogiques.

---

## 🛡️ Contrôle d'Accès & Matrice des Droits (RBAC)

Le système implémente un contrôle d'accès granulaire fondé sur les rôles :

| Fonctionnalité / Périmètre | Direction des Études (Admin) | Enseignant / Professeur | Étudiant / Délégué |
| :--- | :---: | :---: | :---: |
| Configuration des promotions, filières et semestres | ✅ Création / Édition | ❌ Aucun accès | ❌ Aucun accès |
| Affectation des matières et coefficients | ✅ Gestion totale | 👁️ Consultation | ❌ Aucun accès |
| Saisie et modification des notes | ✅ Saisie & Déverrouillage | ✅ Uniquement ses matières | ❌ Lecture seule après publication |
| Lancement du calcul des moyennes globales | ✅ Exécution manuelle/auto | ❌ Aucun accès | ❌ Aucun accès |
| Clôture semestrielle (Gel des notes) | ✅ Pouvoir exclusif | ❌ Verrouillé | ❌ Aucun accès |
| Consultation du relevé de notes personnel | ✅ Tous les relevés | 👁️ Notes de sa classe | 👁️ Ses propres notes uniquement |

---

## ⚙️ Moteur de Calcul des Moyennes & Logique LMD

La formule de calcul automatisée repose sur les principes académiques normalisés :

1. **Moyenne d'un Module / Matière ($M_m$) :**
   $$M_m = (\text{Note CC} \times 0.40) + (\text{Note Examen} \times 0.60)$$

2. **Moyenne de l'Unité d'Enseignement ($M_{UE}$) :**
   $$M_{UE} = \frac{\sum (M_m \times \text{Coeff}_m)}{\sum \text{Coeff}_m}$$

3. **Moyenne Générale Semestrielle ($MGS$) :**
   $$MGS = \frac{\sum (M_{UE} \times \text{Crédits}_{UE})}{\sum \text{Crédits}_{UE}}$$

> [!NOTE]
> Le système applique automatiquement la règle de **compensation intra-UE** si la moyenne de l'UE est supérieure ou égale à 10/20 et qu'aucune note éliminatoire n'a été enregistrée.

---

## 📐 Modèle de Données & Schéma Relationnel

```mermaid
erDiagram
    UTILISATEUR ||--o| ENSEIGNANT : "est"
    UTILISATEUR ||--o| ETUDIANT : "est"
    PROMOTION ||--|{ ETUDIANT : "inscrit"
    PROMOTION ||--|{ UNITE_ENSEIGNEMENT : "programme"
    UNITE_ENSEIGNEMENT ||--|{ MATIERE : "contient"
    ENSEIGNANT ||--o{ MATIERE : "enseigne"
    ETUDIANT ||--o{ EVALUATION : "obtient"
    MATIERE ||--|{ EVALUATION : "porte sur"

    PROMOTION {
        int id PK
        string nom "ex: Licence 2 Informatique"
        int anneeAcademique "2024-2025"
    }

    UNITE_ENSEIGNEMENT {
        int id PK
        string code "ex: UE-INF301"
        string libelle "Génie Logiciel & BDD"
        int credits "Crédits ECTS"
    }

    MATIERE {
        int id PK
        string libelle "ex: Python / Django"
        float coefficient "ex: 3.0"
        int enseignant_id FK
    }

    EVALUATION {
        int id PK
        int etudiant_id FK
        int matiere_id FK
        string type "CONTROLE_CONTINU | EXAMEN | RATTRAPAGE"
        float note "Valeur / 20"
        datetime date_saisie
    }
```

---

## 📂 Structure du Projet Django

L'application respecte les conventions architecturales Django en séparant le domaine métier en applications modulaires :

```text
gestion_ecole/
├── manage.py
├── core/                           # Configuration principale du projet
│   ├── settings.py                 # Configuration BDD PostgreSQL, Auth & Middleware
│   ├── urls.py                     # Routeur principal
│   └── wsgi.py
├── accounts/                       # Gestion des utilisateurs et de l'authentification
│   ├── models.py                   # CustomUser (Rôles : Admin, Enseignant, Étudiant)
│   ├── forms.py                    # Formulaires de connexion et sécurisation
│   └── views.py                    # Contrôleurs de session
├── academics/                      # Gestion de la scolarité et du cursus LMD
│   ├── models.py                   # Promotion, Filiere, UniteEnseignement, Matiere
│   └── views.py                    # Gestion des maquettes pédagogiques
├── evaluations/                    # Moteur des notes et calcul des moyennes
│   ├── models.py                   # Evaluation, Note, Bulletin, Deliberation
│   ├── services.py                 # Logique métier pure (calculs de moyennes, pondérations)
│   ├── views.py                    # Écrans de saisie professeurs et vues étudiants
│   └── export.py                   # Génération des relevés et bulletins PDF/Excel
└── templates/                      # Vues HTML (Bootstrap / Tailwind CSS)
    ├── base.html
    ├── accounts/
    └── evaluations/
```

---

## 🚀 Installation & Démarrage Local

### Prérequis
- **Python** 3.10 ou supérieur
- **PostgreSQL** 14 ou supérieur (en local ou conteneurisé)
- **Git**

### Étapes d'installation

1. **Cloner le dépôt :**
   ```bash
   git clone https://github.com/chtoure/gestion_ecole.git
   cd gestion_ecole
   ```

2. **Créer et activer un environnement virtuel :**
   ```bash
   # Sur Windows (PowerShell) :
   python -m venv env
   .\env\Scripts\Activate.ps1

   # Sur Linux / macOS :
   python3 -m venv env
   source env/bin/activate
   ```

3. **Installer les dépendances :**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurer les variables d'environnement :**
   Créez un fichier `.env` à la racine du projet inspiré de l'exemple ci-dessous :
   ```env
   SECRET_KEY="votre_cle_secrete_django_pour_le_dev"
   DEBUG=True
   DB_NAME=gestion_ecole_db
   DB_USER=postgres
   DB_PASSWORD=postgres
   DB_HOST=localhost
   DB_PORT=5432
   ```

5. **Exécuter les migrations de base de données :**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Créer un compte administrateur :**
   ```bash
   python manage.py createsuperuser
   ```

7. **Lancer le serveur de développement :**
   ```bash
   python manage.py runserver
   ```
   L'application est accessible sur : `http://127.0.0.1:8000/`.

---

## 👨‍💻 Auteur & Références

**Chabane TOURE**  
*Développeur Full-Stack | Ingénieur Logiciel*  
- **GitHub :** [@chtoure](https://github.com/chtoure)  
- **Projet :** [github.com/chtoure/gestion_ecole](https://github.com/chtoure/gestion_ecole)

---
*Projet académique et technique développé pour l'Institut de Formation aux Normes et Technologies de l'Informatique (IFNTI) — Janvier à Mars 2025.*
