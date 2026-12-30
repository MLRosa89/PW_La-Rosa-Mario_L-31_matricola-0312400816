import numpy as np
import pandas as pd

from pathlib import Path

#configurazione del dataframe per la tabella dei dati degli operatori
df_operatori=pd.DataFrame(columns=("nome_operatore","mansione"))

#compilazione della colonna nome_operatore con assegnazione di numero progressivo
df_operatori["nome_operatore"]=[f"Operatore_{i}" for i in range(1, 311)]

#definizione di un array con le mansioni degli operatori e della relativa numerosità individuata
lavoratori=np.array(["assitenza clienti"]*50+["operatore front office"]*70+["consulente"]*70+
                     ["coordinatore di progetto"]*40+["agronomo"]*40+["geometra"]*20+
                     ["architetto del verde"]*20)

#definizione di un rng per le estrazioni casuali e, data l'assegnazione di un seme specifico, ripetibili
rng72=np.random.default_rng(72)

#randomizzazione dei dati estratti (per non avere blocchi di mansioni uguali)
rng72.shuffle(lavoratori)

#compilazione della colonna mansione con i dati estratti
df_operatori["mansione"]=lavoratori

#duplicazione di intere righe scelte casualmente
duplicati=df_operatori.sample(frac=0.10, random_state=42)
df_clienti=pd.concat([df_operatori, duplicati]).sort_index(kind="stable") #inserimento delle righe duplicate e ordinamento dell'indice

#cancellazione dei valori di alcune righe scelte casualmente, ad esclusione del contenuto della prima colonna
cancellati=df_operatori.sample(frac=0.05, random_state=6).index
df_operatori.loc[cancellati, df_operatori.columns[1:]]=None

#impostazione del percorso da utilizzare
path=Path("_2_File csv")

#scrittura sul file 2.operatori_da_revisionare.csv delle colonne compilate precedentemente
df_operatori.to_csv(path/"2.0.operatori_da_revisionare.csv", index=False, sep=";", encoding="utf-8")