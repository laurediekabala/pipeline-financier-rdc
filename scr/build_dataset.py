# src/build_dataset.py

import os
import pandas as pd
from scr.extract import extract_pdf_financials
from scr.clean import clean_financial_data 
from prefect import task

@task(name="Construction du dataset global", description="Cette tâche construit le dataset global à partir des fichiers PDF.", retries=3, retry_delay_seconds=10)
def build_global_dataset(data):

    all_data = []

    for file in os.listdir(data):
        if file.endswith(".pdf"):
            path = os.path.join(data, file)

            company_name = file.replace(".pdf", "")

            df = extract_pdf_financials(path)
            df = clean_financial_data(df)

            df["company"] = company_name

            all_data.append(df)

    final_df = pd.concat(all_data, ignore_index=True)

    return final_df