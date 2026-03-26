# 🐳 Guide Docker pour le Pipeline Finance

## 📋 Prérequis

- Docker installé (https://www.docker.com/products/docker-desktop)
- Docker Compose (inclus avec Docker Desktop)

## 🚀 Démarrage Rapide

### 1️⃣ Préparer la configuration

```bash
# Copier le fichier de configuration
cp .env.docker .env

# Éditer .env avec vos identifiants Gmail
# Remplacez:
# - GMAIL_EMAIL=votre.email@gmail.com
# - GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
```

### 2️⃣ Construire et lancer le conteneur

```bash
# Construire les images
docker-compose build

# Démarrer les services
docker-compose up -d

# Voir les logs en temps réel
docker-compose logs -f pipeline
```

### 3️⃣ Accéder aux services

- **Dashboard Prefect:** http://localhost:4200
- **MySQL Database:** localhost:3306
  - User: `lauredie`
  - Password: `lauredie`
  - Database: `finance_db`

---

## 📊 Architecture Docker

```
┌─────────────────────────────────────────┐
│         Docker Compose Network          │
├─────────────────────────────────────────┤
│                                         │
│  ┌──────────────────┐                   │
│  │  Pipeline Finance│                   │
│  │  (run_scheduler) │                   │
│  └────────┬─────────┘                   │
│           │                             │
│    ┌──────┴───────┐                     │
│    │              │                     │
│    ▼              ▼                     │
│  ┌──────┐  ┌──────────────┐             │
│  │MySQL │  │ Prefect      │             │
│  │ 3306 │  │ Server 4200  │             │
│  └──────┘  └──────────────┘             │
│                                         │
└─────────────────────────────────────────┘
```

---

## 🛠️ Commandes Utiles

### Voir les logs
```bash
# Tous les services
docker-compose logs

# Un service spécifique
docker-compose logs -f pipeline
docker-compose logs -f mysql
docker-compose logs -f prefect_server

# Dernières 50 lignes
docker-compose logs --tail=50
```

### Arrêter les services
```bash
# Arrêter tous les services
docker-compose down

# Arrêter et supprimer les volumes (données persistantes)
docker-compose down -v
```

### Redémarrer
```bash
# Redémarrer tous les services
docker-compose restart

# Redémarrer un service spécifique
docker-compose restart pipeline
```

### Accéder au conteneur
```bash
# Accéder au shell du conteneur pipeline
docker-compose exec pipeline bash

# Exécuter une commande
docker-compose exec pipeline python main.py
```

### Reconstruire après des changements
```bash
# Reconstruire l'image
docker-compose build --no-cache

# Relancer
docker-compose up -d
```

---

## 🐛 Dépannage

### Erreur: "Impossible de se connecter à MySQL"
- Vérifier que le service MySQL est en cours d'exécution: `docker-compose ps`
- Vérifier les logs: `docker-compose logs mysql`
- Les services prennent quelques secondes pour démarrer

### Erreur: "Impossible d'envoyer l'email"
- Vérifier les identifiants Gmail dans `.env`
- Vérifier que la connexion Internet fonctionne
- Vérifier les logs: `docker-compose logs pipeline`

### Erreur: "Port 4200 déjà utilisé"
- Modifier le `docker-compose.yml`:
  ```yaml
  ports:
    - "4201:4200"  # Utiliser le port 4201 à la place
  ```

---

## 📦 Production

Pour le déploiement en production:

1. **Utiliser une base de données managée** (AWS RDS, Google Cloud SQL, etc.)
   - Modifier `docker-compose.yml` pour pointer vers la DB externe

2. **Utiliser un registre Docker** (Docker Hub, AWS ECR, etc.)
   ```bash
   docker tag pipeline_finance:latest your-registry/pipeline-finance:latest
   docker push your-registry/pipeline-finance:latest
   ```

3. **Utiliser Kubernetes** ou une plateforme d'orchestration
   - Générer les manifests depuis le `docker-compose.yml`:
   ```bash
   kompose convert -f docker-compose.yml -o k8s/
   ```

4. **Activer HTTPS et authentification**
   - Utiliser Nginx en reverse proxy
   - Configurer des certificats SSL

---

## 📚 Ressources

- Docker Documentation: https://docs.docker.com/
- Docker Compose: https://docs.docker.com/compose/
- Prefect Docker: https://docs.prefect.io/guides/deployment/docker/

**Créé le:** 26 Mar 2026
