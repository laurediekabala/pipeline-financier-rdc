# 📧 Configuration Gmail pour les Notifications

## 🔐 Créer un Mot de Passe d'Application Gmail

Suivez ces étapes pour générer un mot de passe sécurisé:

### Étape 1: Activer l'authentification à deux facteurs
1. Allez à https://myaccount.google.com
2. Cliquez sur **Sécurité** (colonne de gauche)
3. Activez **Authentification à deux facteurs** si ce n'est pas fait

### Étape 2: Générer un mot de passe d'application
1. Toujours dans **Sécurité**, cherchez **Mots de passe des applications**
2. Sélectionnez:
   - Appareil: **Windows PC** (ou votre OS)
   - Appli: **Mail**
3. Google génère un mot de passe à 16 caractères (sans espaces)

### Étape 3: Configurer .env.local
Ouvrez `.env.local` et mettez à jour:

```env
GMAIL_EMAIL=votre.email@gmail.com
GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
NOTIFY_EMAIL=votre.email@gmail.com
```

**Important:** 
- Remplacez les `x` par le mot de passe généré
- Ne supprimez pas les espaces du mot de passe Gmail
- Ne commettez **PAS** ce fichier dans Git!

---

## ✅ Tester la Configuration

```powershell
python email_config.py
```

Si tout fonctionne:
```
✅ Credentials email configurés avec succès!
   Email: votre.email@gmail.com
   Notifications vers: votre.email@gmail.com
```

---

## 📨 Notifications du Pipeline

Vous recevrez maintenant des emails:

### ✅ En cas de succès
```
Sujet: ✅ Pipeline Finance - Exécution Réussie

Contenu:
- Nombre de lignes traitées
- Heure de l'exécution
```

### ❌ En cas d'erreur
```
Sujet: ❌ Pipeline Finance - Erreur

Contenu:
- Description de l'erreur
- Heure de l'erreur
```

---

## 🔧 Dépannage

### Erreur: "Login credentials invalid"
- Vérifiez le mot de passe d'application (pas votre mot de passe Gmail normal!)
- Assurez-vous que l'authentification à deux facteurs est activée

### Erreur: "Connection refused"
- Vérifiez votre connexion Internet
- Gmail peut bloquer les connexions non sécurisées (utilisez toujours STARTTLS)

### Pas de réception d'email
- Vérifiez l'adresse email dans `NOTIFY_EMAIL`
- Vérifiez les spams/courrier indésirable
- Vérifiez les logs: `prefect flow-run logs <run-id>`

---

## 📚 Ressources
- Google Account Security: https://myaccount.google.com/security
- Gmail App Passwords: https://support.google.com/accounts/answer/185833

**Créé le:** 25 Mar 2026
