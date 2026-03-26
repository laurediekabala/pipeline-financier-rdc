# 📊 Pipeline Finance - Guide de Déploiement

## 🚀 Déploiement du Pipeline avec Planificateur 10 minutes

### Étape 1: Créer le Block MySQL (une seule fois)
```powershell
python block.py
```
✅ Cela crée et sauvegarde votre block MySQL dans Prefect

### Étape 2: Déployer le Pipeline
```powershell
python deploy.py
```
✅ Cela crée un déploiement avec un planificateur 10 minutes

### Étape 3: Démarrer le Prefect Server (Terminal 1)
```powershell
prefect server start
```
🌐 L'UI sera accessible à: http://localhost:4200

### Étape 4: Démarrer un Agent (Terminal 2)
```powershell
prefect agent start -q default
```
🤖 L'agent exécutera les flows planifiés

### Étape 5: Vérifier les Exécutions
- Allez à http://localhost:4200
- Naviguez vers **Deployments**
- Cherchez **"pipeline-finance-10min"**
- Cliquez pour voir l'historique des exécutions

---

## 📝 Structure du Projet

```
pipeline_finance/
├── main.py              # Flow principal avec planificateur
├── block.py             # Configuration du block MySQL
├── deploy.py            # Script de déploiement
├── prefect.yaml         # Configuration Prefect
├── .env.local           # Variables d'environnement (NE PAS VERSIONNER)
├── requirements.txt     # Dépendances Python
└── data/                # Données en entrée
    └── *.pdf
```

---

## 🔍 Monitoring

### Voir les logs en temps réel
```powershell
prefect flow-run list
prefect flow-run get <flow-run-id>
```

### Voir les exécutions du déploiement
```powershell
prefect deployment get "pipeline-finance-10min"
```

### Arrêter le pipeline
```powershell
# Désactiver le déploiement
prefect deployment set-schedule pipeline-finance-10min --rrule "FREQ=MINUTELY;INTERVAL=0"

# Ou supprimer complètement
prefect deployment delete pipeline-finance-10min
```

---

## ⚙️ Configuration

### Modifier l'intervalle (ex: 5 minutes au lieu de 10)
Éditer `main.py`:
```python
schedule = IntervalSchedule(interval=timedelta(minutes=5))
```

Puis redéployer:
```powershell
python deploy.py
```

### Modifier la connexion à la base de données
Éditer `.env.local`:
```
DB_USERNAME=votre_user
DB_PASSWORD=votre_password
DB_HOST=votre_host
DB_PORT=3306
DB_NAME=votre_db
```

---

## 🐛 Dépannage

### Erreur: "Block not found"
```powershell
python block.py  # Créer le block d'abord
```

### Erreur: "Agent not running"
```powershell
prefect agent start -q default  # Démarrer l'agent dans un terminal séparé
```

### Vérifier l'état du Server
```powershell
prefect config view
prefect server health
```

---

## 📚 Documentation Officielle
- Prefect: https://docs.prefect.io
- Schedules: https://docs.prefect.io/v3/deploy/flow-deployments
- SQLAlchemy Connector: https://prefecthq.github.io/prefect-sqlalchemy/

---

**Créé le:** 25 Mar 2026  
**Version Prefect:** 3.0.0+
