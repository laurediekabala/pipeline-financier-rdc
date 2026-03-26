#!/usr/bin/env python
"""
Planificateur simple pour exécuter le pipeline toutes les 10 minutes.
Exécute: python run_scheduler.py
"""

import schedule
import time
from datetime import datetime
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv(".env.local")

# Importer après le chargement des variables
from main import main_flow

def run_pipeline():
    """Exécuter le pipeline"""
    try:
        print("\n" + "="*60)
        print(f"⏱️  Exécution du pipeline - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60)
        main_flow()
        print("✅ Pipeline exécuté avec succès!\n")
    except Exception as e:
        print(f"❌ Erreur lors de l'exécution: {e}\n")

def start_scheduler():
    """Démarrer le planificateur"""
    
    print("🚀 Démarrage du planificateur de pipeline...")
    print(f"📅 Exécution toutes les 10 minutes")
    print(f"🏃 Première exécution: maintenant")
    print(f"📧 Notifications email activées: {os.getenv('GMAIL_EMAIL', 'non configuré')}")
    print("\n⏳ Le pipeline s'exécutera automatiquement...")
    print("💡 Appuyez sur Ctrl+C pour arrêter\n")
    
    # Exécuter immédiatement une première fois
    run_pipeline()
    
    # Planifier les exécutions toutes les 10 minutes
    schedule.every(10).minutes.do(run_pipeline)
    
    # Boucle infinie
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n⛔ Planificateur arrêté par l'utilisateur")

if __name__ == "__main__":
    start_scheduler()
