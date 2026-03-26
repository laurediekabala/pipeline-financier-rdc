#!/usr/bin/env python
"""
Script de diagnostic pour tester l'envoi d'email Gmail.
Exécute: python test_email.py
"""

import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import socket

# Charger les variables d'environnement
load_dotenv(".env.local")

def diagnose_email():
    """Diagnostic complet de la configuration email"""
    
    print("=" * 60)
    print("🔍 DIAGNOSTIC EMAIL GMAIL")
    print("=" * 60)
    
    gmail_email = os.getenv("GMAIL_EMAIL")
    gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")
    notify_email = os.getenv("NOTIFY_EMAIL", gmail_email)
    
    # Vérifier les variables
    print("\n1️⃣  VÉRIFICATION DES VARIABLES")
    print("-" * 60)
    
    if not gmail_email:
        print("❌ GMAIL_EMAIL non défini")
        return False
    print(f"✅ GMAIL_EMAIL: {gmail_email}")
    
    if not gmail_app_password:
        print("❌ GMAIL_APP_PASSWORD non défini")
        return False
    print(f"✅ GMAIL_APP_PASSWORD: {gmail_app_password[:5]}...{gmail_app_password[-5:]}")
    
    print(f"✅ NOTIFY_EMAIL: {notify_email}")
    
    # Vérifier la connectivité
    print("\n2️⃣  VÉRIFICATION DE LA CONNECTIVITÉ")
    print("-" * 60)
    
    try:
        socket.create_connection(("smtp.gmail.com", 587), timeout=5)
        print("✅ Connexion à smtp.gmail.com:587 OK")
    except Exception as e:
        print(f"❌ Erreur de connexion: {e}")
        return False
    
    # Tester SMTP
    print("\n3️⃣  TEST SMTP")
    print("-" * 60)
    
    try:
        print("📡 Connexion SMTP...")
        server = smtplib.SMTP('smtp.gmail.com', 587, timeout=10)
        server.set_debuglevel(1)  # Affiche les détails du protocole
        
        print("🔒 STARTTLS...")
        server.starttls()
        
        print(f"🔐 Authentification avec {gmail_email}...")
        server.login(gmail_email, gmail_app_password)
        print("✅ Authentification réussie!")
        
        # Construire l'email
        print("\n4️⃣  CONSTRUCTION DE L'EMAIL")
        print("-" * 60)
        
        msg = MIMEMultipart()
        msg['From'] = gmail_email
        msg['To'] = notify_email
        msg['Subject'] = "✅ Test Diagnostic - Pipeline Finance"
        
        body = """
🧪 EMAIL DE TEST DIAGNOSTIC

Cet email a été envoyé via le script de diagnostic.

Si vous recevez ce message, votre configuration email fonctionne correctement!

--- INFORMATIONS ---
Serveur: smtp.gmail.com
Port: 587
Protocole: STARTTLS
Email d'envoi: """ + gmail_email + """
Email de réception: """ + notify_email + """

--- PROCHAINES ÉTAPES ---
1. Redéployez le pipeline: python deploy.py
2. Le pipeline enverra des emails automatiquement

Cordialement,
Pipeline Finance 🚀
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        print("📧 Envoi de l'email...")
        server.send_message(msg)
        print("✅ Email envoyé avec succès!")
        
        server.quit()
        
        print("\n" + "=" * 60)
        print("✅ DIAGNOSTIC RÉUSSI!")
        print("=" * 60)
        print(f"\n📨 Vérifiez votre email: {notify_email}")
        print("   (Vérifiez aussi les spams/courrier indésirable)")
        print("\n💡 Si vous ne recevez toujours pas l'email:")
        print("   1. Vérifiez que l'authentification 2FA est activée")
        print("   2. Vérifiez que c'est un mot de passe d'APPLICATION (pas le mot de passe Gmail)")
        print("   3. Vérifiez les paramètres de sécurité Gmail")
        print("   4. Essayez de générer un nouveau mot de passe d'application")
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ ERREUR D'AUTHENTIFICATION")
        print(f"   {e}")
        print("\n💡 Solutions:")
        print("   - L'authentification 2FA doit être ACTIVÉE")
        print("   - Utilisez un MOT DE PASSE D'APPLICATION (16 caractères avec espaces)")
        print("   - Pas votre mot de passe Gmail habituel")
        print("   - Générez un nouveau mot de passe d'application sur https://myaccount.google.com")
        return False
        
    except smtplib.SMTPException as e:
        print(f"❌ ERREUR SMTP: {e}")
        return False
        
    except Exception as e:
        print(f"❌ ERREUR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    diagnose_email()
