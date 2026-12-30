import numpy as np
import pandas as pd

from X_ByClaude_capoluoghi import capoluoghi
from pathlib import Path

#configurazione del dataframe per la tabella dei dati dei clienti
df_clienti=pd.DataFrame(columns=("nome_cliente","città","regione","data_iscrizione"))

#compilazione della colonna nome_cliente con assegnazione di numero progressivo
df_clienti["nome_cliente"]=[f"Cliente_{i}" for i in range(1, 501)]

#definizione di un rng per le estrazioni casuali e, data l'assegnazione di un seme specifico, ripetibili
rng19=np.random.default_rng(19)

#estrazione casuale di righe intere con le coppie capoluogo-Regione
estr_residenza=rng19.choice(capoluoghi, size=500, replace=True, axis=0)

#compilazione delle colonne città e regioni con i valori estratti precedentemente
df_clienti["città"]=estr_residenza[:, 0]
df_clienti["regione"]=estr_residenza[:, 1]

#definizione di un arco temporale
arco_temp=pd.date_range(start="2023-01-01", end="2025-12-31", freq="D")

#estrazione casuale di un numero tra 0 e 1 per ognuno dei 36 mesi considerati
peso_mesi=rng19.random(36)**2

#definizione della probabilità da usare per l'estrazione
probabilità=peso_mesi[(arco_temp.year-2023)*12+arco_temp.month-1]

#estrazione casuale delle date di iscrizione, attribuendo la probabilità definita prima
estr_date=rng19.choice(arco_temp, size=500, p=probabilità/probabilità.sum())

#compilazione della colonna data_iscrizione con le date estratte
df_clienti["data_iscrizione"]=estr_date

#duplicazione di intere righe scelte casualmente
duplicati=df_clienti.sample(frac=0.10, random_state=42)
df_clienti=pd.concat([df_clienti, duplicati]).sort_index(kind="stable") #inserimento delle righe duplicate e ordinamento dell'indice

#cancellazione dei valori di alcune righe scelte casualmente, ad esclusione del contenuto della prima colonna
cancellati=df_clienti.sample(frac=0.05, random_state=6).index
df_clienti.loc[cancellati, df_clienti.columns[1:]]=None

#impostazione del percorso da utilizzare
path=Path("_2_File csv")

#scrittura del file 1.clienti_da_revisionare.csv con le colonne compilate precedentemente
df_clienti.to_csv(path/"1.0.clienti_da_revisionare.csv", index=False, sep=";", encoding="utf-8")