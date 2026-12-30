import numpy as np
import pandas as pd

from X_ByClaude_capoluoghi import capoluoghi
from pathlib import Path

#configurazione del dataframe per la tabella dei dati dei fornitori
df_fornitori=pd.DataFrame(columns=("nome_fornitore","città","regione","tipologia","fornitura"))

#compilazione della colonna nome_fornitore con assegnazione di numero progressivo
df_fornitori["nome_fornitore"]=[f"Fornitore_{i}" for i in range(1, 501)]

#definizione di un rng per le estrazioni casuali e, data l'assegnazione di un seme specifico, ripetibili
rng23=np.random.default_rng(23)

#estrazione casuale di righe intere con le coppie capoluogo-Regione
estr_residenza=rng23.choice(capoluoghi, size=500, replace=True, axis=0)

#compilazione delle colonne città e regioni con i valori estratti precedentemente
df_fornitori["città"]=estr_residenza[:, 0]
df_fornitori["regione"]=estr_residenza[:, 1]

#definizione di un array con le tipologie di fornitore e le relative forniture individuate
fornitori=np.array([
    ["giardiniere (lavoro in proprio)","lavori di manutenzione ordinaria"],
    ["potatore (lavoro in proprio)","lavori di potatura"],
    ["azienda di manutenzione del verde","lavori di manutenzione del verde"],
    ["azienda di realizzazione giardini","realizzazione di giardini, sia dal lato strutturale che dal lato del verde"],
    ["azienda di installazione impianti","realizzazione e manutenzione di impianti di irrigazione e impianti elettrici da esterno"],
    ["azienda per trattamenti fitosanitari e disinfestazioni","trattamenti per lotta a parassiti, insetti e piccoli animali"],
    ["azienda per lo smaltimento del verde","smaltimento di rifiuti da lavori di giardinaggio"],
    ["vivaio","piante, alberi, vasi, prodotti per il giardinaggio"],
    ["negozio del fai da te","piante, vasi, prodotti e attrezzi per il giardinaggio, arredo per il giardino"]
    ])

#estrazione casuale di righe intere con le coppie tipologia-fornitura
estr_fornitore=rng23.choice(fornitori, size=500, replace=True, axis=0)

#compilazione delle colonne tipologia e fornitura con i valori estratti precedentemente
df_fornitori["tipologia"]=estr_fornitore[:, 0]
df_fornitori["fornitura"]=estr_fornitore[:, 1]

#duplicazione di intere righe scelte casualmente
duplicati=df_fornitori.sample(frac=0.10, random_state=42)
df_fornitori=pd.concat([df_fornitori, duplicati]).sort_index(kind="stable") #inserimento delle righe duplicate e ordinamento dell'indice

#cancellazione dei valori di alcune righe scelte casualmente, ad esclusione del contenuto della prima colonna
cancellati=df_fornitori.sample(frac=0.05, random_state=6).index
df_fornitori.loc[cancellati, df_fornitori.columns[1:]]=None

#impostazione del percorso da utilizzare
path=Path("_2_File csv")

#scrittura sul file 3.fornitori_da_revisionare.csv delle colonne compilate precedentemente
df_fornitori.to_csv(path/"3.0.fornitori_da_revisionare.csv", index=False, sep=";", encoding="utf-8")