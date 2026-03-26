# 📊 Pipeline Data Engineering - États Fina### 🏢 Entreprises Couverte (RDC)

| Secteur | Entreprises |
|---------|-------------|
| **Bancaire** | Banque Centrale du Congo, BGFI Bank, Rawbank, Equity BCDC |
| **Mines** | Gecamines, Kamoa Copper, Mining Company Katanga, Société Minière de Kolwezi |
| **Énergie** | SNEL (Électricité), Regideso (Eau) |
| **Agroalimentaire** | AgroBiz, Bracongo, Brasserie Simba, Pharma Congo |
| **Télécommunications** | Airtel, Vodacom |
| **Logistique & Transport** | Congo Airways, Transport Congo Logistique |
| **Autres** | Marsavco, Cimenterie de Lukala |

---

## 📊 Données Simulées - Objectif Pédagogique

### Qu'est-ce que la Simulation?

Les **états financiers PDF** inclus dans ce projet sont **générés synthétiquement** pour:

✅ **Démonstration du Pipeline**
- Montrer les capacités de traitement de données financières
- Tester l'extraction OCR et le nettoyage
- Valider l'architecture data engineering

✅ **Apprentissage en Data Engineering**
- Pratiquer l'extraction de données non-structurées
- Apprendre le nettoyage et le feature engineering
- Maîtriser les pipelines d'orchestration (Prefect)

✅ **Protection des Données Réelles**
- Pas d'utilisation de données confidentielles
- Conformité aux régulations de confidentialité
- Sécurité et éthique respectées

### Structure des Données Simulées

Les données simulées reproduisent la structure réelle des états financiers:

```
📄 PDF Simulé (2000-2025)
├── Bilan (Assets, Liabilities, Equity)
├── Compte de Résultats (Revenue, Expenses, Net Income)
├── Ratios Financiers (Liquidité, Solvabilité, Rentabilité)
└── Notes Explicatives
```

### Réalisme des Données

- 📊 **Valeurs financières** cohérentes avec les secteurs d'activité
- 📈 **Tendances temporelles** réalistes (2000-2025)
- 🏢 **Variabilité** entre les secteurs (banque vs mines vs énergie)
- 💡 **Anomalies contrôlées** pour tester le nettoyage

---

### 🏢 Entreprises Couverte (RDC)

## 🎯 À Propos du Projet

Ce projet est un **pipeline data engineering complet** dédié à l'extraction, au traitement et à l'analyse des états financiers de **20 grandes entreprises de la République Démocratique du Congo (RDC)**.

### 📌 Note Importante

**Les états financiers utilisés dans ce projet sont simulés à des fins de démonstration et d'apprentissage en data engineering.** Ils sont basés sur des structures réalistes d'états financiers mais ne représentent pas les véritables données financières des entreprises mentionnées.

### 📈 Objectifs du Projet

Le pipeline automatise l'ensemble du processus de data engineering:

1. **📥 Extraction des Données**
   - Récupération des états financiers au format PDF
   - Couverture temporelle: **2000 à 2025**
   - **20 entreprises** de la RDC (secteurs: banque, mines, énergie, etc.)

2. **🧹 Nettoyage des Données**
   - Normalisation des formats
   - Gestion des valeurs manquantes
   - Suppression des anomalies
   - Harmonisation des structures de données

3. **⚙️ Feature Engineering**
   - Calcul des ratios financiers
   - Création d'indicateurs de performance
   - Transformation des variables
   - Enrichissement des données

4. **💾 Stockage Optimisé**
   - Sauvegarde en base de données **MySQL**
   - Structure relationnelle pour les analyses
   - Historique complet (2000-2025)

5. **📧 Automatisation et Monitoring**
   - Exécution automatique **toutes les 10 minutes**
   - Notifications email en cas de succès/erreur
   - Dashboard de monitoring en temps réel

---

## 🏢 Entreprises Couverte (RDC)

| Secteur | Entreprises |
|---------|-------------|
| **Bancaire** | Banque Centrale du Congo, BGFI Bank, Rawbank, Equity BCDC |
| **Mines** | Gecamines, Kamoa Copper, Mining Company Katanga, Société Minière de Kolwezi |
| **Énergie** | SNEL (Électricité), Regideso (Eau) |
| **Agroalimentaire** | AgroBiz, Bracongo, Brasserie Simba, Pharma Congo |
| **Télécommunications** | Airtel, Vodacom |
| **Logistique & Transport** | Congo Airways, Transport Congo Logistique |
| **Autres** | Marsavco, Cimenterie de Lukala |

---

## 🎓 Contexte Académique & Professionnel

Ce projet a été conçu pour:

### 🎯 **Pour les Data Engineers**
- Portfolio projet complet (extraction → nettoyage → ML-ready)
- Démonstration de compétences en orchestration (Prefect)
- Containerisation production-ready (Docker)
- Automatisation et monitoring

### 🏫 **Pour les Étudiants**
- Apprentissage pratique du data engineering
- Cas d'étude réaliste (secteur financier RDC)
- Compréhension des états financiers
- Bonnes pratiques de pipeline de données

### 🏢 **Pour les Organisations**
- Template reproductible pour d'autres projets
- Architecture scalable et maintenable
- Notifications et monitoring intégrés
- Prêt pour adaptation avec vraies données

---

### Flux de Données

```
PDF Files (2000-2025)
         ↓
    📥 EXTRACTION (scr/extract.py)
         ↓
    🧹 NETTOYAGE (scr/clean.py)
         ↓
    ⚙️  FEATURE ENGINEERING (scr/feature.py)
         ↓
    🏗️  CONSTRUCTION DATASET (scr/build_dataset.py)
         ↓
    💾 STOCKAGE MYSQL (main.py)
         ↓
    📊 ANALYTICS & REPORTING
```

### Modules Principaux

| Module | Fonction | Description |
|--------|----------|-------------|
| `extract.py` | Extraction OCR | Convertit les PDF en données structurées |
| `clean.py` | Nettoyage | Normalise et valide les données |
| `feature.py` | Feature Engineering | Crée les indicateurs financiers |
| `build_dataset.py` | Agrégation | Construit le dataset global |
| `main.py` | Orchestration | Pipeline Prefect complet |

---

## 🚀 Démarrage en 3 Étapes

### 1️⃣ Prérequis - Docker Uniquement!

**Une seule dépendance:**
- **Docker Desktop** (https://www.docker.com/products/docker-desktop)

✅ Aucune installation Python, MySQL, Tesseract, etc. requise!

### 2️⃣ Configuration

```bash
# Copier le fichier de configuration
cp .env.docker .env

# Éditer .env avec vos identifiants Gmail
# (pour les notifications)
```

### 3️⃣ Lancement

```bash
# Démarrer tous les services
docker-compose up -d

# Voir les logs
docker-compose logs -f pipeline
```

✅ **C'est fini!** Le pipeline s'exécutera automatiquement.

---

## 📊 Services Disponibles

| Service | Accès | Description |
|---------|-------|-------------|
| **Dashboard Prefect** | http://localhost:4200 | Monitoring du pipeline en temps réel |
| **Base de Données MySQL** | localhost:3306 | Stockage des états financiers |
| **Pipeline Scheduler** | Arrière-plan | Exécution automatique toutes les 10 minutes |

---

## 📧 Notifications Automatiques

Vous recevrez un email **après chaque exécution** du pipeline:

### ✅ Succès
```
Sujet: ✅ Pipeline Finance - Exécution Réussie

Contenu:
- Nombre de lignes financières traitées
- Nombre d'entreprises mises à jour
- Heure d'exécution
- Période couverte (2000-2025)
```

### ❌ Erreur
```
Sujet: ❌ Pipeline Finance - Erreur

Contenu:
- Description détaillée de l'erreur
- Entreprise affectée
- Heure de l'erreur
- Actions correctives recommandées
```

---

## 🐳 Architecture Docker

```
┌─────────────────────────────────────────────┐
│      Docker Compose Network                 │
├─────────────────────────────────────────────┤
│                                             │
│  🚀 Pipeline Finance Scheduler              │
│     ├─ Extraction PDF → OCR                 │
│     ├─ Nettoyage données                    │
│     ├─ Feature Engineering                  │
│     └─ Stockage MySQL                       │
│     (Exécution: toutes les 10 minutes)      │
│                                             │
│  💾 MySQL Database                          │
│     └─ États financiers 2000-2025           │
│                                             │
│  📈 Prefect Dashboard                       │
│     └─ Monitoring en temps réel             │
│                                             │
└─────────────────────────────────────────────┘
```

---

## 🔒 Sécurité

### Protection des Données

- ✅ Les identifiants sensibles sont masqués avec `SecretStr`
- ✅ Les fichiers `.env` ne sont pas versionés
- ✅ La base de données a des credentials sécurisés
- ✅ Les logs ne contiennent pas les données sensibles
- ✅ Chiffrement des mots de passe en base de données

### Confidentialité

- ✅ Accès sécurisé via Docker (isolé du système)
- ✅ Données protégées dans la base de données MySQL
- ✅ Communications chiffrées (STARTTLS pour email)

---

## 📚 Documentation Complète

| Document | Contenu |
|----------|---------|
| **DOCKER.md** | Guide complet Docker et déploiement |
| **DEPLOYMENT.md** | Configuration Prefect et scheduling |
| **EMAIL_SETUP.md** | Configuration des notifications Gmail |
| **main.py** | Code principal du pipeline |

---

## 🛠️ Commandes Utiles

### Avec Docker Compose
```bash
# Démarrer
docker-compose up -d

# Arrêter
docker-compose down

# Voir les logs
docker-compose logs -f pipeline

# Redémarrer
docker-compose restart
```

### Avec Makefile (plus simple)
```bash
# Voir toutes les commandes disponibles
make help

# Démarrer
make up

# Arrêter
make down

# Logs
make logs

# Redémarrer
make restart
```

---

## 📊 Structure des Données

### Schéma Base de Données

```sql
-- Tableau principal: financial_data
├── company (VARCHAR) - Nom de l'entreprise
├── year (INT) - Année (2000-2025)
├── revenue (DECIMAL) - Chiffre d'affaires
├── net_income (DECIMAL) - Résultat net
├── assets (DECIMAL) - Total actifs
├── liabilities (DECIMAL) - Total passifs
├── equity (DECIMAL) - Capitaux propres
├── ratios_... (DECIMAL) - Ratios financiers calculés
└── processed_at (TIMESTAMP) - Date de traitement
```

---

## 🎯 Cas d'Usage

Ce pipeline est idéal pour:

1. **📊 Analyses Financières**
   - Comparaison de performance entre entreprises
   - Analyse de tendances 2000-2025
   - Benchmarking sectoriel

2. **🤖 Machine Learning**
   - Prédiction de performance
   - Détection d'anomalies financières
   - Classification de risque

3. **📈 Business Intelligence**
   - Dashboards de monitoring
   - Rapports automatisés
   - Alertes sur anomalies

4. **🔬 Recherche Académique**
   - Études économétriques
   - Analyse de marché RDC
   - Publications scientifiques

---

## ⚡ Performance

| Métrique | Valeur |
|----------|--------|
| **Fréquence d'exécution** | Toutes les 10 minutes |
| **Temps de traitement** | ~2-5 minutes par cycle |
| **Entreprises** | 20 (RDC) |
| **Années couvertes** | 2000-2025 (25 ans) |
| **Enregistrements** | 500+ par exécution |
| **Uptime** | 24/7 |

---

## 🚀 Déploiement en Production

Pour déployer en environnement de production:

1. **Utiliser une base de données managée**
   - AWS RDS MySQL
   - Google Cloud SQL
   - Azure Database for MySQL

2. **Héberger sur une plateforme**
   - AWS ECS / ECR
   - Google Cloud Run
   - Heroku
   - DigitalOcean

3. **Sécurité additionnelle**
   - HTTPS/SSL
   - VPN
   - Authentification 2FA
   - Backup automatisés

Voir `DOCKER.md` pour le guide complet.

---

## ❓ Dépannage

### Erreur: "Docker command not found"
→ Installer Docker Desktop (https://www.docker.com)

### Erreur: "Port 4200 already in use"
→ Modifier le port dans `docker-compose.yml`

### Pas de réception d'email
→ Vérifier les identifiants Gmail dans `.env`
→ Vérifier les logs: `docker-compose logs pipeline`

### La base de données ne démarre pas
→ Vérifier l'espace disque: `docker system df`
→ Nettoyer: `docker system prune -v`

---

## 📞 Support & Contribution

Pour toute question ou contribution:
- Consulter la documentation complète (`DOCKER.md`, `DEPLOYMENT.md`)
- Vérifier les logs: `docker-compose logs`
- Éditer les configurations: `.env`

---

## 📋 Pile Technologique

| Composant | Technologie |
|-----------|-------------|
| **Orchestration** | Prefect 3.0 |
| **Base de Données** | MySQL 8.0 |
| **Extraction PDF** | pdfplumber, pytesseract |
| **Data Processing** | Pandas, NumPy |
| **Notification** | SMTP Gmail |
| **Containerisation** | Docker & Docker Compose |
| **Langage** | Python 3.11 |

---

## 📄 Licence

Ce projet est destiné à la **data engineering et l'analyse financière**.

---

## 🎉 Résumé

✅ **Pipeline Data Engineering complet** pour les états financiers RDC  
✅ **100% automatisé** - Exécution toutes les 10 minutes  
✅ **100% containerisé** - Fonctionne sur n'importe quelle machine  
✅ **Notifications email** - Suivi en temps réel  
✅ **Production-ready** - Prêt pour le déploiement  

**Créé le:** 26 Mars 2026  
**Version:** 1.0  
**Status:** ✅ Production Ready

