import pdfplumber
import pandas as pd
import re
from prefect import task
# Chemin vers votre fichier
@task(name="Extraction des données financières depuis PDF", description="Cette tâche extrait les données financières des PDF et les organise dans un DataFrame.",retries=3, retry_delay_seconds=10)
def extract_pdf_financials(pdf_path):
    data = []
    
    with pdfplumber.open(pdf_path) as pdf:
        # 1. Extraction du nom de l'entreprise (Page 1) [cite: 1]
        first_page_text = pdf.pages[0].extract_text() or ""
        company_match = re.search(r"États\s*Financiers\s*-\s*(.*)", first_page_text)
        
        company_name = "Inconnu"
        if company_match:
            # On récupère le nom et on retire "RDC" à la fin
            company_name = company_match.group(1).strip()
            company_name = re.sub(r"\s*RDC$", "", company_name, flags=re.IGNORECASE)

        # 2. Parcours de toutes les pages (Années 2000 à 2025) [cite: 2, 6, 42, 57]
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue

            # Extraction de l'année [cite: 2, 42]
            year_match = re.search(r"Année\s*[:\s]*(\d{4})", text)
            year = int(year_match.group(1)) if year_match else None
        
            # Fonction interne pour extraire proprement les montants
            def extract_value(label):
                # Ce pattern cherche le label, saute les caractères inutiles (", :), 
                # puis capture le nombre avec son signe moins éventuel [cite: 3, 5, 42]
                pattern = rf"{label}.*?([-]?[\d\.]+)"
                match = re.search(pattern, text)
                if match:
                    try:
                        return float(match.group(1))
                    except ValueError:
                        return None
                return None

            # On compile les données de la page [cite: 3, 4, 5, 42]
            data.append({
                "annee": year,
                "entreprise": company_name,
                "CA": extract_value("Chiffre d'affaires"),
                "charges": extract_value("Charges"),
                "resultat_net": extract_value("Résultat net"),
                "actifs": extract_value("Actifs"),
                "passifs": extract_value("Passifs"),
                "capitaux_propres": extract_value("Capitaux propres"),
                "flux_operationnel": extract_value("Flux opérationnel"),
                "flux_investissement": extract_value("Flux d'investissement"), # Gère les négatifs [cite: 5, 13]
                "flux_financement": extract_value("Flux de financement")
            })

    # Conversion en tableau Pandas
    return pd.DataFrame(data)

