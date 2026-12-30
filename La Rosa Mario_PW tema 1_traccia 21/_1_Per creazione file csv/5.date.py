import pandas as pd

from pathlib import Path

#configurazione del dataframe per la tabella delle date
df_date=pd.DataFrame(columns=("ID_data","giorno","mese","anno"))

#definizione di un arco temporale
arco_temp=pd.date_range(start="2023-01-01", end="2025-12-31", freq="D")

#compilazione delle colonne ID_data, giorno, mese e anno utilizzando i valori dell'arco temporale
df_date["ID_data"]=arco_temp
df_date["giorno"]=(arco_temp).day
df_date["mese"]=(arco_temp).month
df_date["anno"]=(arco_temp).year

#impostazione del percorso da utilizzare
path=Path("_2_File csv")

#scrittura sul file 5.date_da_revisionare.csv delle colonne compilate precedentemente
df_date.to_csv(path/"5.0.date_da_revisionare.csv", index=False, sep=";", encoding="utf-8")