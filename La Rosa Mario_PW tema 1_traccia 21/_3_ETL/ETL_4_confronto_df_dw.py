import pandas as pd
import sqlite3

from pathlib import Path

#definizione della funzione per controllare i dati caricati sul dw
def controllo_caricamento(report):

    #definizione del percorso da utilizzare
    path=Path("_2_File csv")

    #definizione della connessione al dw
    conn=sqlite3.connect("_4_DW_startup.sqlite")

    #definizione di un dizionario che correla i file csv alle tabelle del dw
    df_dw={"1.1.clienti_corretto.csv":"clienti", "2.1.operatori_corretto.csv":"operatori", 
            "3.1.fornitori_corretto.csv":"fornitori", "4.1.servizi_corretto.csv":"servizi",
            "5.1.date_corretto.csv":"date", "7.1.fatti_richieste_corretto.csv":"richieste"}

    #definizione di un ciclo che confronta le righe presenti nel file csv e le righe preseti nella tabella relativa
    for nome, tab in df_dw.items():
        righe_df=len(pd.read_csv(path/f"{nome}", sep=";", encoding="utf-8"))
        righe_tab=(pd.read_sql(f"SELECT COUNT(*) FROM {tab}", conn).iloc[0, 0])
        esito=""
        if righe_df==righe_tab:
            esito="Dati caricati correttamente"
        else:
            esito="Errore caricamento dati"

        #costruzione del report
        confronto=[
            f"Data controllo: {pd.Timestamp.now():%d-%m-%Y %H:%M:%S}\n" #inserimento della data del controllo
            f"\nTabella {tab}:"
            f"\n Righe presenti nel file {nome}: {righe_df}",
            f"\n Righe presenti nella tabella {tab} del database: {righe_tab}",
            "\n=====> "+f" {esito}\n",
            "\n"+"="*70+"\n"
        ] 
        txt="\n".join(confronto)+"\n"

        #definizione del formato del report
        with open(report, "a", encoding="utf-8") as f:
            f.write(txt)

    #chiusura della connessione al dw
    conn.close()