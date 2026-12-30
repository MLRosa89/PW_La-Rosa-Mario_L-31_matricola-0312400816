import pandas as pd

from pathlib import Path

#configurazione del dataframe per la tabella dei dati dei servizi
df_servizi=pd.DataFrame(columns=("numero_servizio","fornitura","servizio"))

#compilazione della colonna numero_servizio con assegnazione di numero progressivo
df_servizi["numero_servizio"]=[f"Servizio_{i}" for i in range(1, 33)]

#definizione della lista dei servizi in base alla tipologia di lavorazioni fornite
catalogo=[
    ("lavori di manutenzione ordinaria",
        ["taglio prato", "travaso piante", "piantumazione", "irrigazione/innaffiatura","pulizia giardino"]),
    ("lavori di potatura",
        ["potatura alberi sotto i 5 metri", "potatura alberi sopra i 5 metri","potatura alberi caduti"]),
    ("lavori di manutenzione del verde",
        ["taglio prato", "travaso piante", "piantumazione", "irrigazione/innaffiatura", "pulizia giardino"]),
    ("progettazione di giardini, sia dal lato strutturale che dal lato del verde",
        ["progettazione architettonica degli esterni", "progettazione del verde"]),
    ("realizzazione e manutenzione di impianti di irrigazione e impianti elettrici da esterno",
        ["realizzazione impianto di irrigazione", "realizzazione impianto elettrico da esterno",
         "manutenzione impianto di irrigazione", "manutenzione impianto elettrico da esterno"]),
    ("trattamenti per lotta a parassiti, insetti e piccoli animali",
        ["trattamento con fitosanitari (parassiti)", "disinfestazione da insetti", "disinfestazione da piccoli animali"]),
    ("smaltimento di rifiuti da lavori di giardinaggio",
        ["smaltimento rifiuti da giardinaggio"]),
    ("piante, alberi, vasi, prodotti per il giardinaggio",
        ["vendita piante", "vendita alberi", "vendita vasi", "vendita prodotti per il giardinaggio"]),
    ("piante, vasi, prodotti e attrezzi per il giardinaggio, arredo per il giardino",
        ["vendita piante", "vendita vasi", "vendita prodotti per il giardinaggio", "vendita attrezzi per il giardinaggio",
         "vendita arredo da esterno"])
]

#definizione delle liste separate
forniture=[]
servizi=[]
for fornitura, lista_servizi in catalogo:
    forniture+=[fornitura]*len(lista_servizi)
    servizi+=lista_servizi

#compilazione delle colonne fornitura e servizio con i dati recuperati dalle liste precedenti
df_servizi["fornitura"]=forniture
df_servizi["servizio"]=servizi

#duplicazione di intere righe scelte casualmente
duplicati=df_servizi.sample(frac=0.10, random_state=42)
df_servizi=pd.concat([df_servizi, duplicati]).sort_index(kind="stable") #inserimento delle righe duplicate e ordinamento dell'indice

#cancellazione dei valori di alcune righe scelte casualmente, ad esclusione del contenuto della prima colonna
cancellati=df_servizi.sample(frac=0.05, random_state=6).index
df_servizi.loc[cancellati, df_servizi.columns[1:]]=None

#impostazione del percorso da utilizzare
path=Path("_2_File csv")

#scrittura sul file 4.servizi_da_revisionare.csv delle colonne compilate precedentemente
df_servizi.to_csv(path/"4.0.servizi_da_revisionare.csv", index=False, sep=";", encoding="utf-8")