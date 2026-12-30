import numpy as np
import pandas as pd

from pathlib import Path

#configurazione del dataframe per la tabella dei dati delle richieste
df_richieste=pd.DataFrame(columns=("numero_richiesta","nome_cliente","nome_operatore","nome_fornitore",
                                   "numero_servizio", "data_inserimento_richiesta","data_chiusura_richiesta",
                                   "stato","importo","valutazione"))

#impostazione del percorso da utilizzare
path=Path("_2_File csv")

#apertura in lettura dei file csv da utilizzare
df_clienti=pd.read_csv(path/"1.0.clienti_da_revisionare.csv", sep=";")
df_operatori=pd.read_csv(path/"2.0.operatori_da_revisionare.csv", sep=";")
df_fornitori=pd.read_csv(path/"3.0.fornitori_da_revisionare.csv", sep=";")
df_servizi=pd.read_csv(path/"4.0.servizi_da_revisionare.csv", sep=";")

#definizione di un rng per le estrazioni casuali e, data l'assegnazione di un seme specifico, ripetibili
rng96=np.random.default_rng(96)

#creazione di un dataframe che unisca, PRIMA clienti e fornitori che hanno in comune la città e che DOPO unisca
# questo ai servizi che hanno in comune la fornitura
#in questa maniera non saranno presenti richieste fuori logica (esempio: cliente di Palermo chiede ad un fornitore 
# di Torino un servizio che loro non forniscono)
merge_df_cfs=((df_clienti.merge(df_fornitori, on="città")   #cfs sta per clienti-fornitori-servizi
              .merge(df_servizi, on="fornitura"))
              .dropna()) #eliminazione delle righe dove ci sono valori vuoti

#estrazione casuale delle colonne selezionate del dataframe merge_df_cfs, con estrazione di righe intere
estr_cfs=rng96.choice(merge_df_cfs[["nome_cliente","data_iscrizione","nome_fornitore","numero_servizio"]], 
                    size=600, replace=False, axis=0)

#conversione dei campi data_iscrizione in oggetti data/ora (necessario per eseguire calcoli sulle date)
data_iscrizione=pd.to_datetime(estr_cfs[:, 1])

#impostazione di un ciclo che vada ad estrarre delle date di richiesta tenendo conto della data di iscrizione
# del cliente, per evitare richieste antecedenti, e considerando che i servizi seguono in qualche modo 
# le stagioni e, quindi, il susseguirsi dei mesi
data_richiesta=[]
for d in data_iscrizione:
    if pd.isna(d):  #data di iscrizione mancante
        data_richiesta.append(None)
        continue
    arc_tempo=pd.date_range(start=d, end="2025-12-31", freq="D")
    priorità=np.array([5 if mese in [4, 5, 6, 9] #i mesi in cui ci sono più richieste
                       else 3 if mese in [3, 7, 10] #i mesi con richieste intemedie
                       else 1 for mese in arc_tempo.month]) #i mesi con meno richieste
    probabilità=priorità/priorità.sum() #definizione della probabilità, considerando che la somma deve essere 1
    estrazione=rng96.choice(arc_tempo, p=probabilità)
    data_richiesta.append(estrazione)

#estrazione casuale del nome operatore, escludendo le righe con valori nulli
estr_operatore=rng96.choice(df_operatori.dropna()["nome_operatore"], size=600, replace=True)

#compilazione della colonna numero_richiesta con assegnazione di numero progressivo
df_richieste["numero_richiesta"]=[f"Richiesta_{i}" for i in range(1, 601)]

#compilazione delle colonne nome_cliente, nome_operatore, nome_fornitore, numero_servizio, 
# data_inserimento_richiesta con i valori estratti precedentemente
df_richieste["nome_cliente"]=estr_cfs[:, 0]
df_richieste["nome_operatore"]=estr_operatore
df_richieste["nome_fornitore"]=estr_cfs[:, 2]
df_richieste["numero_servizio"]=estr_cfs[:, 3]
df_richieste["data_inserimento_richiesta"]=data_richiesta

#impostazione del percorso da utilizzare per la lettura del file 6.01.servizi_durata_costo.csv
path_sdc=Path("_1_Per creazione file csv") #sdc sta per servizi-durata-costo

#apertura in lettura del file csv da utilizzare come base per i calcoli a seguire
df_durata_costo=pd.read_csv(path_sdc/"6.01.servizi_durata_costo.csv", sep=";", decimal=",")

#creazione di un dataframe che unisca alcune colonne del dataframe richieste ad alcune del dataframe durata_costo
# che hanno in comune numero_servizio
#in questa maniera il dataframe riporta, per ogni servizio, la durata e il costo medio
merge_df_rdc=(df_richieste[["numero_servizio","data_inserimento_richiesta"]] #rdc sta per richieste-durata-costo
              .merge(df_durata_costo[["numero_servizio", "durata_media", "costo_medio"]], on="numero_servizio"))

#si parte dal dato medio per ottenere dei dati che si discostano da esso secondo dei valori stabiliti (Gaussiana)
# si prende il valore in maniera assoluta, considerando che alcuni valori sono bassi e potrebbero andare 
# sotto lo 0 e fornire dati negativi
durata_servizio=np.abs(rng96.normal(loc=merge_df_rdc["durata_media"], scale=0.6)) #scale è scelto casualmente
costo_servizio=np.abs(rng96.normal(loc=merge_df_rdc["costo_medio"], scale=6)) #scale è scelto casualmente

#creazione di un fattore che servirà per moltiplicare la durata e il costo unitario
# così da rendere la situazione più verosimile e non avere solo dati riferiti alla singola unità
k=rng96.integers(1, 4, size=600)

#configurazione di un dataframe in cui riportare la durata e il costo "verosimile" moltiplicato per il fattore k
df_dc=pd.DataFrame({"durata_servizio":durata_servizio*k, # dc sta per durata-costo
                    "costo_servizio":costo_servizio*k})

#per ogni valore di durata del servizio si effettua la divisione per 8 considerando che una giornata lavorativa 
# sia di 8 ore e, inoltre, al numero ottenuto si aggiunge un numero estratto casualmente che serve per lavorare 
# la pratica (presa in carico, assegnazione, ecc.)
giorni_necessari=((df_dc["durata_servizio"]//8)+rng96.integers(2, 6, size=1)).round(1)

#per ottenere la data di chiusura della richiesta si aggiunge, alla data di inserimento richiesta, un numero 
# di giorni ottenuti dall'estrazione giorni_necessari
df_richieste["data_chiusura_richiesta"]=pd.to_datetime(df_richieste["data_inserimento_richiesta"]
                                                       )+pd.to_timedelta(giorni_necessari, unit="D")

#per ogni valore di costo del servizio, si aggiunge il 10% per le spese di spedizione o per le spese di intervento tecnico
importo=(df_dc["costo_servizio"]*1.1).round(2)

#compilazione della colonna importo con i valori estratti precedentemente
df_richieste["importo"]=importo

#creazione di un array con i valori della valutazione del serizio
valutazione=np.array(["1 stella","2 stelle","3 stelle","4 stelle","5 stelle"])

#attribuzione di alcuni valori di probabilità di estrazione (la somma deve essere uguale a 1)
probabilità_v=[0.1, 0.15, 0.2, 0.35, 0.2]

#compilazione della colonna valutazione con un'estrazione casuale che tenga conto delle probabilità
df_richieste["valutazione"]=rng96.choice(valutazione, size=600, replace=True, p=probabilità_v)

#creazione di un array con i valori degli stati del servizio
stato=np.array(["completata", "annullata"])

#attribuzione di alcuni valori di probabilità di estrazione (la somma deve essere uguale a 1)
probabilità_s=[0.9, 0.1]

#compilazione della colonna stato che considera che, se la data di chiusura richiesta è oltre il 01/01/2026
# periodo limite considerato, lo stato deve essere "da completare"
# altrimenti, si avvia un'estrazione casuale che tenga conto delle probabilità
df_richieste["stato"]=np.where(df_richieste["data_chiusura_richiesta"]>"2025-12-31", "da completare", 
                               rng96.choice(stato, size=len(df_richieste["stato"]), replace=True, p=probabilità_s))

#eliminazione delle data che vanno oltre l'intervallo di tempo considerato
df_richieste["data_chiusura_richiesta"]=df_richieste["data_chiusura_richiesta"].where(
    df_richieste["data_chiusura_richiesta"]<="2025-12-31")

#eliminazione delle valutazioni che hanno come stato "da completare" o "annullata"
df_richieste["valutazione"]=df_richieste["valutazione"].where(
    df_richieste["data_chiusura_richiesta"].notna()
    & (df_richieste["stato"]!="annullata"))

#eliminazione degli importi che hanno come stato "da completare" o "annullata"
df_richieste["importo"]=df_richieste["importo"].where(
    df_richieste["data_chiusura_richiesta"].notna()
    & (df_richieste["stato"]!="annullata"))

#duplicazione di intere righe scelte casualmente
duplicati=df_richieste.sample(frac=0.10, random_state=42)
df_richieste=pd.concat([df_richieste, duplicati]).sort_index(kind="stable") #inserimento delle righe duplicate e ordinamento dell'indice

#cancellazione dei valori di alcune righe scelte casualmente, ad esclusione del contenuto della prima colonna
cancellati=df_richieste.sample(frac=0.05, random_state=6).index
df_richieste.loc[cancellati, df_richieste.columns[1:]]=None

#scrittura sul file 6.richieste_da_revisionare.csv delle colonne compilate precedentemente
df_richieste.to_csv(path/"6.0.richieste_da_revisionare.csv", index=False, sep=";", encoding="utf-8")