import sqlite3

#definizione della funzione per creare il database
def crea_dw():

    ##definizione della connessione al dw
    conn=sqlite3.connect("_4_DW_startup.sqlite")

    #attivazione del controllo sulle chiavi esterne
    conn.execute("PRAGMA foreign_keys = ON;")

    #definizione ed esecuzione dello script in SQL per la creazione del dw
    conn.executescript("""

    --eliminazione delle tabelle preesistenti
    DROP TABLE IF EXISTS richieste;
    DROP TABLE IF EXISTS clienti;
    DROP TABLE IF EXISTS operatori;
    DROP TABLE IF EXISTS fornitori;
    DROP TABLE IF EXISTS servizi;
    DROP TABLE IF EXISTS date;

    --definizione e creazione delle varie tabelle del dw

    CREATE TABLE clienti (
        ID_cliente      INTEGER PRIMARY KEY,
        nome_cliente    TEXT,
        città           TEXT,
        regione         TEXT,
        data_iscrizione DATE
    );

    CREATE TABLE operatori (
        ID_operatore     INTEGER PRIMARY KEY,
        nome_operatore   TEXT,
        mansione         TEXT
    );

    CREATE TABLE fornitori (
        ID_fornitore     INTEGER PRIMARY KEY,
        nome_fornitore   TEXT,
        città            TEXT,
        regione          TEXT,
        tipologia        TEXT,
        fornitura        TEXT
    );

    CREATE TABLE servizi (
        ID_servizio      INTEGER PRIMARY KEY,
        numero_servizio  TEXT,
        fornitura        TEXT,
        servizio         TEXT
    );

    CREATE TABLE date (
        ID_data     DATE PRIMARY KEY,
        giorno      INTEGER,
        mese        INTEGER,
        anno        INTEGER
    );

    CREATE TABLE richieste (
        ID_richiesta                                INTEGER PRIMARY KEY,
        ID_cliente                                  INTEGER NOT NULL,
        ID_operatore                                INTEGER NOT NULL,
        ID_fornitore                                INTEGER NOT NULL,
        ID_servizio                                 INTEGER NOT NULL,
        data_inserimento_richiesta                  DATE NOT NULL,
        data_chiusura_richiesta                     DATE,
        stato                                       TEXT,
        importo                                     REAL,
        valutazione                                 TEXT,

        --definizione delle chiavi esterne
        FOREIGN KEY (ID_cliente)                    REFERENCES clienti(ID_cliente),
        FOREIGN KEY (ID_operatore)                  REFERENCES operatori(ID_operatore),
        FOREIGN KEY (ID_fornitore)                  REFERENCES fornitori(ID_fornitore),
        FOREIGN KEY (ID_servizio)                   REFERENCES servizi(ID_servizio),
        FOREIGN KEY (data_inserimento_richiesta)    REFERENCES date(ID_data),
        FOREIGN KEY (data_chiusura_richiesta)       REFERENCES date(ID_data)
    );
    """)

    #conferma delle modifiche apportate
    conn.commit()

    #chiusura della connessione al dw
    conn.close()