import pandas as pd

#definizione della funzione correggi_testo
def correggi_testo(df):
    df.columns=(df.columns #considerazione solo delle intestazioni delle colonne
                .str.strip() #eliminazione degli spazi iniziali e finali
                .str.replace(r"\s+", "_", regex=True) #sostituzione degli spazi intermedi con _
                )

    #selezione delle sole colonne di tipo testo (quelle numeriche non possono avere spazi vuoti e non hanno
    # caratteri da normalizzare)
    colonne_testo=df.select_dtypes(include=["object", "string"]).columns

    #per ogni colonna, eliminazione degli spazi iniziali e finali e normalizzazione dei caratteri
    for col in colonne_testo:
        df[col]=(df[col]
                 .astype("string")
                 .str.strip() #eliminazione degli spazi iniziali e finali
                 .str.replace(r"\s+", " ", regex=True) #sostituzione degli spazi multipli intermedi con un solo spazio
                 .replace("", None) #sostituzione delle stringhe vuote con valore nullo
                 .str.lower() #trasformazione di tutti i caratteri in minuscolo
                )
        
    return df 

#definizione della funzione correggi date
def correggi_date(df):
    #per ogni colonna che abbia la parola "data", trasformazione della data nel formato descritto
    for col in df.columns:
        if "data" in col.lower():
            date=pd.to_datetime(df[col], errors="coerce")
            df[col]=date.dt.strftime("%d-%m-%Y")
    return df

#definizione della funzione rimuovi righe nulle
def rimuovi_righe_nulle(df):
    #controllo di tutte le colonne, a parte la prima: se sono vuote, vengono eliminate e l'indice reimpostato
    df=df.dropna(subset=df.columns[1:], how="all").reset_index(drop=True)
    return df

#definizione della funzione rimuovi duplicati
def rimuovi_duplicati(df):
    #eliminazione dei duplicati e reimpostazione l'indice
    df=df.drop_duplicates().reset_index(drop=True)
    return df

#definizione della funzione crea id
def crea_id(df, nuovo_id):
    #inserimento di una nuova colonna
    df.insert(0, nuovo_id, range(1, len(df) + 1))
    return df