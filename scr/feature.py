import  pandas as pd
from prefect import task
from scr.build_dataset import build_global_dataset

@task(name="Feature Engineering", description="Cette tâche effectue l'ingénierie des fonctionnalités sur le dataset.", retries=3, retry_delay_seconds=10)
def feature_engineering(df):
     df=build_global_dataset(df)
     df['ratio marge'] = round((df['resultat_net'] / df['CA'])*100,2)
     df['ratio endettement'] = round((df['passifs'] / df['actifs'])*100,2)
     df['ratio rentabilité'] = round((df['resultat_net'] / df['actifs'])*100,2)
     df["ratio de solvabilité"] = round((df["capitaux_propres"] / df["passifs"])*100,2)
     df["ratio de liquidité"] = round((df["actifs"] / df["passifs"])*100,2)
     df["ratio_ci"] = round((df["resultat_net"] / df["charges"])*100,2)
     df["ratio_cf"] = round((df["resultat_net"] / df["flux_operationnel"])*100,2)
     df["ratio_cf_invest"] = round((df["flux_operationnel"] / df["flux_investissement"])*100,2)
     return df