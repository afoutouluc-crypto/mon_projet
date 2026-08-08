# Script intelligent de gestion de conversations prospects

**Stage 2026 – Projet d'étude en Python et notions de backend**
Préparé par : Zoulkif Orbite — RIDCODE SYSTEMS

## Contexte

Une entreprise fictive vend des produits/services et dispose d'une liste de
prospects. Ce script :

- identifie automatiquement qui contacter ou relancer ;
- envoie des messages WhatsApp personnalisés ;
- utilise une IA pour analyser les réponses et adapter la conversation ;
- garde un historique complet en base de données.

## Stack technique

- Python 3.x
- MySQL (mysql-connector-python ou SQLAlchemy + PyMySQL)
- API WhatsApp (requests/httpx)
- API IA (SDK Anthropic ou équivalent)
- Flask/FastAPI (webhook)

## Installation

1. Cloner le dépôt puis créer l'environnement virtuel :

   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux/Mac
   venv\Scripts\activate         # Windows
   pip install -r requirements.txt
   ```

2. Copier `.env.example` en `.env` et renseigner les identifiants
   (base de données, token WhatsApp, clé API IA). Ce fichier n'est jamais
   versionné.

3. Créer les tables sur le serveur MySQL distant :

   ```bash
   mysql -h <hote> -P 3306 -u <user> -p < sql/01_creation_tables.sql
   mysql -h <hote> -P 3306 -u <user> -p < sql/02_donnees_test.sql
   ```

4. Lancer le script principal :

   ```bash
   python src/main.py
   ```

## Structure du projet

Voir l'arborescence dans `src/` (db, whatsapp, ia, metier, logs) et `tests/`
pour les tests unitaires correspondants.

## Statut d'avancement

- [ ] Phase 1 : Préparation de l'environnement
- [ ] Phase 2 : Conception du projet
- [ ] Phase 3 : Mise en place de MySQL
- [ ] Phase 4 : Module prospects
- [ ] Phase 5 : Module conversation
- [ ] Phase 6 : Intégration API WhatsApp
- [ ] Phase 7 : Intégration de l'intelligence artificielle
- [ ] Phase 8 : Automatisation du script
