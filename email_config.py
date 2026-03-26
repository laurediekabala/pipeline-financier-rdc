#!/usr/bin/env python
"""
Configuration des notifications email pour le pipeline Prefect.
Exécute: python email_config.py
"""

import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Charger les variables d'environnement
load_dotenv(".env.local")

def test_email_configuration():
    """
    Teste la configuration email Gmail.
    
    Variables d'environnement requises dans .env.local:
    - GMAIL_EMAIL: Votre adresse Gmail (ex: votre.email@gmail.com)
    - GMAIL_APP_PASSWORD: Votre mot de passe d'application Gmail
    - NOTIFY_EMAIL: Email où recevoir les notifications (peut être différent)
    """
    
    gmail_email = os.getenv("GMAIL_EMAIL")
    gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")
    notify_email = os.getenv("NOTIFY_EMAIL", gmail_email)
    
    if not gmail_email or not gmail_app_password:
        print("❌ Erreur: Variables manquantes dans .env.local")
        print("   Ajoutez:")
        print("   - GMAIL_EMAIL=votre.email@gmail.com")
        print("   - GMAIL_APP_PASSWORD=votre_mot_de_passe_app")
        print("\n📖 Consultez EMAIL_SETUP.md pour les instructions")
        return False
    
    try:
        # Tester la connexion SMTP
        print("🔌 Connexion au serveur SMTP Gmail...")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        
        print("🔐 Authentification...")
        server.login(gmail_email, gmail_app_password)
        
        # Envoyer un email de test
        print("📧 Envoi d'un email de test...")
        msg = MIMEMultipart()
        msg['From'] = gmail_email
        msg['To'] = notify_email
        msg['Subject'] = "✅ Test - Configuration Email Pipeline Finance"
        
        body = """
Bonjour,

Cet email confirme que votre configuration email pour le pipeline Finance est correcte!

Vous recevrez désormais:
- ✅ Un email à chaque exécution réussie du pipeline
- ❌ Un email en cas d'erreur

Cordialement,
Pipeline Finance
        """
        
        msg.attach(MIMEText(body, 'plain'))
        server.send_message(msg)
        server.quit()
        
        print("\n✅ Configuration email réussie!")
        print(f"   Email d'envoi: {gmail_email}")
        print(f"   Email de réception: {notify_email}")
        print(f"\n� Un email de test a été envoyé à {notify_email}")
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("❌ Erreur d'authentification!")
        print("   Vérifiez:")
        print("   - L'authentification à deux facteurs est activée")
        print("   - Vous utilisez un mot de passe d'application (pas votre mot de passe Gmail)")
        print("\n📖 Consultez EMAIL_SETUP.md pour les instructions")
        return False
        
    except smtplib.SMTPException as e:
        print(f"❌ Erreur SMTP: {e}")
        return False
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False

if __name__ == "__main__":
    test_email_configuration()

