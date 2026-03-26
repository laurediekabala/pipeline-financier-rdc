# main.py

from scr.feature import feature_engineering
import pandas as pd
from prefect import flow, task
from prefect_sqlalchemy import SqlAlchemyConnector
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv(".env.local")

@task(name="Extraction des données")
def extract_data():
    """Extraire et traiter les données"""
    dataset = feature_engineering("data")
    return dataset

@task(name="Sauvegarde en base de données")
def save_to_database(dataset):
    """Sauvegarder les données dans MySQL"""
    block = SqlAlchemyConnector.load("mysql-finance-db")
    engine = block.get_engine()
    dataset.to_sql("financial_data", con=engine, index=False, if_exists="replace")
    return len(dataset)

@flow(description="Pipeline financier - S'exécute toutes les 10 minutes")
def main_flow():
    """Flow principal du pipeline financier"""
    try:
        # Extraction
        dataset = extract_data()
        print(f"📊 {len(dataset)} lignes extraites")
        
        # Sauvegarde
        rows_saved = save_to_database(dataset)
        print(f"✅ {rows_saved} lignes sauvegardées en base de données!")
        
        # Envoyer notification de succès
        send_email_notification(
            subject="✅ Pipeline Finance - Exécution Réussie",
            message=f"Le pipeline a s'exécuté avec succès!\n\n"
                   f"- Lignes traitées: {rows_saved}\n"
                   f"- Heure: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}"
        )
        
    except Exception as e:
        # Envoyer notification d'erreur
        send_email_notification(
            subject="❌ Pipeline Finance - Erreur",
            message=f"Le pipeline a échoué!\n\n"
                   f"Erreur: {str(e)}\n"
                   f"Heure: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}"
        )
        raise

def send_email_notification(subject: str, message: str):
    """Envoyer une notification email"""
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    
    gmail_email = os.getenv("GMAIL_EMAIL")
    gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")
    notify_email = os.getenv("NOTIFY_EMAIL", gmail_email)
    
    if not gmail_email or not gmail_app_password:
        print("⚠️  Email non configuré - Notification ignorée")
        return
    
    try:
        # Créer le message
        msg = MIMEMultipart()
        msg['From'] = gmail_email
        msg['To'] = notify_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(message, 'plain'))
        
        # Envoyer via SMTP Gmail
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(gmail_email, gmail_app_password)
        server.send_message(msg)
        server.quit()
        
        print(f"📧 Email envoyé à {notify_email}")
        
    except Exception as e:
        print(f"⚠️  Erreur lors de l'envoi de l'email: {e}")

if __name__ == "__main__":
    main_flow()