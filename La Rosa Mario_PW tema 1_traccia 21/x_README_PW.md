# Progetto
La Rosa Mario_PW tema 1_traccia 21_Dashboard

## Descrizione
Il progetto prevede la creazione di una Dashboard interattiva, tramite appositi filtri, per l'analisi dei dati della startup "Click @ Green" che si collega al data warehouse "_4_DW_startup.sqlite".
I dati qui presenti vengono caricati, tramite una procedura ETL, scritta sul file "_3_ETL_main.py", che estrae, trasforma e carica i dati della startup provenienti da diverse fonti (possono essere consultati all'interno della cartella "_2_File csv").

## Requisiti
- Python 3.15.2

## Installazione
```bash
- Dopo aver installato python, dal terminale eseguire quanto segue:

creazione ambiente virtuale
	python -m venv .venv

attivazione ambiente virtuale
	.venv\Scripts\activate

installazione librerie python per il progetto
	pip install numpy
	pip install pandas
	pip install streamlit
```

## Procedura esecutiva progetto
```bash
Tramite gli script presenti nella cartella "_1_Per creazione file csv", si ottengono dei file csv che simulano i dati che una startup può ottenere da diverse fonti, come ad esempio dalla piattaforma che gestisce le richieste, dall`app utilizzata dai clienti, dal sistema di gestione degli operatori che erogano il servizio e dall`archivio dei fornitori partner.
Eseguirli uno alla volta, nell`ordine previsto, per ottenere file con dati `sporchi`, come è probabile che accada nella realtà.

Tramite lo script "_3_ETL_main.py" si avvia la procedura ETL che risulta così composta:
- controllo dei file dei dati `sporchi` creati prima, con creazione di un report per analizzare gli errori;
- trasformazione dei dati `sporchi` per ottenere dei dati corretti da poter utilizzare per la creazione del data warehouse;
- controllo dei file dei dati corretti ottenuti dopo la trasformazione, con creazione di un report per analizzare gli eventuali errori residui ed effettuare un confronto con il report dei dati `sporchi`;
- creazione del data warehouse, tramite impostazioni per la creazione di uno schema `a stella` che prevede una tabella dei fatti `richieste` al centro e tutte le altre tabelle collegate a questa tramite apposite chiavi esterne;
- caricamento dei dati corretti sul data warehouse;
- confronto tra i dati dei file csv corretti e i dati effettivamente caricati sul data warehouse.
```

## Avvio dashboard
```bash
per avviare la dashboard, aprire il terminale nella cartella del progetto ed eseguire quanto segue:
	streamlit run _5_Dashboard_C@G.py
```

## Contenuti del progetto
```bash
All`interno della cartella, si trovano i seguenti file:
-"_1_Per creazione file csv": cartella con script per la creazione dei file csv
	-"1.clienty.py": crea file csv dei clienti
	-"2.operatori.py": crea file csv degli operatori
	-"3.fornitori.py": crea file csv dei fornitori
	-"4.servizi.py":creae file csv dei servizi
	-"5.date.py": script per creazione file csv delle date
	-"6.00.ByClaude_servizi_durata_costo_italia_2023-2025.csv": dati forniti dall`IA Claude riguardo durata e costo medio dei servizi di interesse nel triennio 2023-2025
	-"6.01.servizi_durata_costo_csv": dati rivisti rispetto a quelli forniti dall`IA Claude, effettivamente utilizzati nel progetto
	-"6.richieste.py": crea file csv delle richieste
	-"X_ByClaude_capoluoghi.py": script fornito dall`IA Claude per array dei capoluoghi di Provincia e relative Regioni
-"_2_File csv": contiene 2 tipi di file csv, quelli grezzi, da revisionare e quelli corretti tramite procedura ETL
	-"1.0.clienti_da_revisionare.csv": dati clienti grezzi
	-"1.1.clienti_corretto.csv": dati clienti corretti
	-"2.0.operatori_da_revisionare.csv": dati operatori grezzi
	-"2.1.operatori_corretto.csv": dati operatori corretti
	-"3.0.fornitori_da_revisionare.csv": dati fornitori grezzi
	-"3.1.fornitori_corretto.csv": dati fornitori corretti
	-"4.0.servizi_da_revisionare.csv": dati servizi grezzi
	-"4.1.servizi_corretto.csv": dati servizi corretti
	-"5.0.date_da_revisionare.csv": dati date grezzi
	-"5.1.date_corretto.csv": dati date corretti
	-"6.0.richieste_da_revisionare.csv": dati richieste grezzi
	-"6.1.richieste_corretto.csv":  dati richieste corretti
	-"7.1.fatti_richieste_corretto.csv": dati per la tabella dei fatti del dw
-"_3_ETL": contiene script con le funzioni della procedura ETL
	-"ETL_1_controllo_dati.py": controlla i dati dei file csv (duplicati, nulli, date errate)
	-"ETL_2_trasformazione.py": trasforma i dati dei file csv (spazi, duplicati, nulli, date, creazione id)
	-"ETL_3_creazione_dw.py": crea il data warehouse (tabelle dimensioni e fatti, impostazioni di chiavi primarie ed esterne)
	-"ETL_4_confronto_df_dw.py": controlla che i dati dei file csv siano stati caricati correttamente sul dw
-"_3_ETL_main.py": esegue la procedura ETL
-"_4_DW_startup.sqlite": il data warehouse utilizzato
-"_5_Dashboard_C@G.py": crea la dashboard, da eseguire usando il terminale con streamlit
-"data warehouse_a stella.jpg": schema del data warehouse
-"icona_C@G.jpg": icona della startup
-"logo_click@green.jpg": logo della startup
-"report.1_dati_da revisionare.txt": report dei file csv grezzi
-"report.2_dati_corretti.txt": report dei file corretto dopo ETL
-"report.3_controllo_caricamento.txt": report del confronto tra i file csv corretti e le tabelle del dw
-"X_ByClaude_Logo principale.png": immagine fornita dall`IA Claude per la startup
-"X_README.md": file README, per la comprensione basilare del progetto

Se altri file sono presenti, è possibile cancellarli perché non necessari.
```

## Ringraziamenti
Un ringraziamento va a mio padre, che ha ispirato l'obiettivo della startup, e alla mia responsabile, che mi ha concesso tempo per realizzare il progetto e mi ha incoraggiato a dare il massimo.
Ma il ringraziamento più grande e sentito va a mia moglie, che mi ha da sempre spronato a fare di più, a intraprendere un percorso di studi che potesse aiutarmi a livello professionale, che ha sempre creduto in me e che si è fatta carico di tante situazioni pur di farmi studiare e lavorare sul progetto, nonostante le tante difficoltà che stiamo affrontando in questo periodo. 
Grazie di cuore!
