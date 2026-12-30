import pandas as pd
import sqlite3

from pathlib import Path
from _3_ETL.ETL_1_controllo_dati import controllo
from _3_ETL.ETL_2_trasformazione import correggi_testo, correggi_date, rimuovi_righe_nulle, rimuovi_duplicati, crea_id
from _3_ETL.ETL_3_creazione_dw import crea_dw
from _3_ETL.ETL_4_confronto_df_dw import controllo_caricamento

#definizione del percorso principale
path=Path("_2_File csv")

#definizione del ciclo per il controllo dei file csv con creazione del relativo report
for file in path.glob("*da_revisionare.csv"):
    df=pd.read_csv(file, sep=";", encoding="utf-8")
    controllo(df, file.name, report="report.1_dati_da_revisionare.txt")

#applicazione delle funzioni importate ai vari file csv con creazione del relativo file csv corretto
clienti=(
    pd.read_csv(path/"1.0.clienti_da_revisionare.csv", sep=";", encoding="utf-8")
    .pipe(correggi_testo)
    .pipe(correggi_date)
    .pipe(rimuovi_righe_nulle)
    .pipe(rimuovi_duplicati)
    .pipe(crea_id, "ID_cliente"))
clienti.to_csv(path/"1.1.clienti_corretto.csv", index=False, sep=";", encoding="utf-8")

operatori=(
    pd.read_csv(path/"2.0.operatori_da_revisionare.csv", sep=";", encoding="utf-8")
    .pipe(correggi_testo)
    .pipe(correggi_date)
    .pipe(rimuovi_righe_nulle)
    .pipe(rimuovi_duplicati)
    .pipe(crea_id, "ID_operatore"))
operatori.to_csv(path/"2.1.operatori_corretto.csv", index=False, sep=";", encoding="utf-8")

fornitori=(
    pd.read_csv(path/"3.0.fornitori_da_revisionare.csv", sep=";", encoding="utf-8")
    .pipe(correggi_testo)
    .pipe(correggi_date)
    .pipe(rimuovi_righe_nulle)
    .pipe(rimuovi_duplicati)
    .pipe(crea_id, "ID_fornitore"))
fornitori.to_csv(path/"3.1.fornitori_corretto.csv", index=False, sep=";", encoding="utf-8")

servizi=(
    pd.read_csv(path/"4.0.servizi_da_revisionare.csv", sep=";", encoding="utf-8")
    .pipe(correggi_testo)
    .pipe(correggi_date)
    .pipe(rimuovi_righe_nulle)
    .pipe(rimuovi_duplicati)
    .pipe(crea_id, "ID_servizio"))
servizi.to_csv(path/"4.1.servizi_corretto.csv", index=False, sep=";", encoding="utf-8")

date=(
    pd.read_csv(path/"5.0.date_da_revisionare.csv", sep=";", encoding="utf-8")
    .pipe(correggi_testo)
    .pipe(correggi_date)
    .pipe(rimuovi_righe_nulle)
    .pipe(rimuovi_duplicati))
    #non viene creato un nuovo id in quanto ID_data è già valido essendo un id univoco perchè creato come calendario
date.to_csv(path/"5.1.date_corretto.csv", index=False, sep=";", encoding="utf-8")

richieste=(
    pd.read_csv(path/"6.0.richieste_da_revisionare.csv", sep=";", encoding="utf-8")
    .pipe(correggi_testo)
    .pipe(correggi_date)
    .pipe(rimuovi_righe_nulle)
    .pipe(rimuovi_duplicati)
    .pipe(crea_id, "ID_richiesta"))
richieste.to_csv(path/"6.1.richieste_corretto.csv", index=False, sep=";", encoding="utf-8")

#definizione del ciclo per il controllo dei file csv corretti con creazione del relativo report
for file in path.glob("*corretto.csv"):
    df=pd.read_csv(file, sep=";", encoding="utf-8")
    controllo(df, file.name, report="report.2_dati_corretti.txt")

#creazione tabella dei fatti e collegamento delle tabelle dimensioni per creare chiavi referenziali
fatti_richieste=(richieste
    .merge(clienti[["ID_cliente", "nome_cliente"]],on="nome_cliente", how="left")
    .merge(operatori[["ID_operatore", "nome_operatore"]],on="nome_operatore", how="left")
    .merge(fornitori[["ID_fornitore", "nome_fornitore"]],on="nome_fornitore", how="left")
    .merge(servizi[["ID_servizio", "numero_servizio"]],on="numero_servizio", how="left"))
    #non c'è necessità di fare il merge con df_data perchè il file ha già un suo ID_data

#selezione delle sole colonne d'interesse per la tabella dei fatti sul database
fatti_richieste=fatti_richieste[["ID_richiesta", "ID_cliente", "ID_operatore", "ID_fornitore",
               "ID_servizio", "data_inserimento_richiesta", "data_chiusura_richiesta", "stato", "importo", 
               "valutazione"]]

#salvataggio della tabella dei fatti in nuovo file csv
fatti_richieste.to_csv(path/"7.1.fatti_richieste_corretto.csv", index=False, sep=";", encoding="utf-8")

#attivazione della funzione crea_dw
crea_dw()

#definizione della connessione al dw
conn=sqlite3.connect("_4_DW_startup.sqlite")

#caricamento dei file sul dw
clienti.to_sql("clienti", conn, if_exists="append", index=False)
operatori.to_sql("operatori", conn, if_exists="append", index=False)
fornitori.to_sql("fornitori", conn, if_exists="append", index=False)
servizi.to_sql("servizi", conn, if_exists="append", index=False)
date.to_sql("date", conn, if_exists="append", index=False)

fatti_richieste.to_sql("richieste", conn, if_exists="append", index=False)

#conferma delle modifiche apportate
conn.commit()

#chiusura della connessione al dw
conn.close()

#attivazione della funzione di controllo del caricamento dati sul dw e creazione del relativo report
controllo_caricamento(report="report.3_controllo_caricamento.txt")