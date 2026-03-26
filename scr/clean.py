# src/clean.py

import pandas as pd
from prefect import task

@task(name="Nettoyage des données financières", description="Cette tâche nettoie les données financières en supprimant les lignes vides et en remplissant les valeurs manquantes.", retries=3, retry_delay_seconds=10)
def clean_financial_data(df):
    
    # Suppression des lignes vides
    df = df.dropna(subset=["annee"])

    # Types
    numeric_cols = df.columns.drop(["annee","entreprise"])
    df[numeric_cols] = df[numeric_cols].astype(float)

    # Tri temporel
    df = df.sort_values("annee")

    # Remplissage intelligent
    if (df.isnull().sum()).all()>0:
         df = df.fillna(method="ffill")

    # Suppression doublons
    if (df.duplicated().sum()).all()>0 :
        df = df.drop_duplicates(subset=["annee"])

    return df