import pandas as pd

#definizione della funzione controllo
def controllo(df, nome, report):
    #controllo dei valori nulli
    nulli=df.columns[df.isna().any()] #colonne che hanno valori nulli

    if nulli.empty:
        dettaglio_nulli="\nNessun valore nullo trovato."
    else:
        righe_nulle=df[df.isna().any(axis=1)] #righe che hanno valori nulli
        dettaglio_nulli=""
        for indice in righe_nulle.index:
            r=(f"\n riga {indice} :\n")
            dettaglio_nulli+=r  #aggiunge l'indice della riga con valori nulli
            for col in nulli:
                if pd.isna(df.loc[indice, col]): #controlla che le coordiante colonna/riga indichino un valore nullo
                    c=(f" colonna {col} : valore null\n")
                    dettaglio_nulli+=c #aggiunge il nome della colonna con valore nullo sulla riga indicata prima
            if "stato" in df.columns:
                dettaglio_nulli+=(
                    "\n I valori nulli possono essere giustificati solo se la richiesta è 'annullata' o 'da completare'"
                    f"\n Il valore dello stato della richiesta è : {df.loc[indice,"stato"]}\n"
                    )

    #controllo delle righe duplicate
    duplicati=df[df.duplicated(keep=False)].dropna() #riporta tutte le righe duplicate, scartando quelle con valori nulli

    if duplicati.empty:
        dettaglio_duplicati="\nNessuna riga duplicata trovata."
    else:
        dettaglio_duplicati=""
        for indice in duplicati.index:
            r=f"\n riga {indice} :"
            dettaglio_duplicati+=r #aggiunge l'indice della riga duplicata
            for col in df.columns:
                v=f" {df[col][indice]};"
                dettaglio_duplicati+=v #aggiunge i dati che si trovano nella riga duplicata indicata prima

    #controllo del formato delle date
    colonne_data=[c for c in df.columns if "data" in c.lower()] #controlla le colonne che contengono "data", trasformando in minuscolo
    df_date=df[colonne_data]    
    dettaglio_date=""
    if df_date.empty:
        dettaglio_date="\nNessuna colonna con date trovata"
    else:
        for col in df_date.columns:
            formato_amg=pd.to_datetime(df_date[col], format="%Y-%m-%d", errors="coerce") #controllo formato aaaa-mm-gg
            formato_gma=pd.to_datetime(df_date[col], format="%d-%m-%Y", errors="coerce") #controllo formato gg-mm-aaaa
            convertita=formato_amg.fillna(formato_gma)
            non_valide=df_date[convertita.isna()&df_date[col].notna()] #valori convertiti in NaT escludendo i valori iniziali non validi

            if non_valide.empty:
                dettaglio_date="\nNessuna data non valida trovata"
            else:
                for indice, valore in non_valide[col].items():
                    dettaglio_date+=(f"\ncolonna {col}: {len(non_valide)} valori non validi\n\n riga {indice}: {valore}")
                    #aggiunge le coordiante della data mancante

    #costruzione del report
    controlli=[
        f"Data controllo: {pd.Timestamp.now():%d-%m-%Y %H:%M:%S}\n" #inserimento della data del controllo
        f"\nFile selezionato: {nome}",
        f"Dimensione: {df.shape}",
        f"\nTipi di dato:\n{df.dtypes}",
        f"\nValori nulli:\n{dettaglio_nulli}",
        f"\nRighe duplicate:\n{dettaglio_duplicati}",
        f"\nDate non valide:\n{dettaglio_date}",
        "\n"+"="*50+"\n",
    ]
    txt="\n".join(controlli)+"\n"

    #definizione del formato del report
    with open(report, "a", encoding="utf-8") as f:
        f.write(txt)

    return df