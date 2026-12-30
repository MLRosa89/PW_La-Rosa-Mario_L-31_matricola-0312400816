import pandas as pd
import sqlite3
import streamlit as st

#configurazione base della pagina
st.set_page_config(page_title="Dashboard PW21_La Rosa Mario", layout="wide", initial_sidebar_state="collapsed")

#impostazione immagine startup
col1, col2, col3=st.columns([1, 2.5, 1])
with col1:
    st.header("", anchor="home-page")
with col2:
    st.image("logo_click@green.jpg", use_container_width=True)

#impostazione titolo dashboard
st.markdown(
    "# Analisi dei dati - Triennio :color[2023]{foreground=#317256}/"
    ":color[2024]{foreground=#419873}/:color[2025]{foreground=#52bf90}",
    text_alignment="center")
st.divider()

#utilizzo della funzione @st.cache_data per salvare il risultato della funzione che viene creata nel seguito
# si evita, così, di doverla eseguire ad ogni caricamento dell'app
@st.cache_data

#definizione della funzione carica_dati per importare i dati dal data warehouse
def carica_dati():
    conn=sqlite3.connect("_4_DW_startup.sqlite")
    query="""
        SELECT
            r.ID_richiesta,
            c.ID_cliente,
            c.regione,
            o.nome_operatore,
            f.tipologia AS tipologia_fornitore,
            s.servizio,
            r.data_inserimento_richiesta AS data_inserimento,
            r.data_chiusura_richiesta AS data_chiusura,
            r.stato,
            r.importo,
            r.valutazione
        FROM richieste   r
        JOIN clienti     c ON r.ID_cliente   = c.ID_cliente
        JOIN operatori   o ON r.ID_operatore = o.ID_operatore
        JOIN fornitori   f ON r.ID_fornitore = f.ID_fornitore
        JOIN servizi     s ON r.ID_servizio  = s.ID_servizio
        JOIN date       di ON r.data_inserimento_richiesta = di.ID_data
        LEFT JOIN date  dc ON r.data_chiusura_richiesta    = dc.ID_data
    """
    df=pd.read_sql(query, conn)

    query2="""
        SELECT c.* 
        FROM clienti c
        JOIN date d  ON c.data_iscrizione = d.ID_data
    """
    df_clienti=pd.read_sql(query2, conn)

    conn.close()

    #trasformazione delle date per poter effettuare confronti
    df["data_inserimento"]=pd.to_datetime(df["data_inserimento"], errors="coerce", dayfirst=True)
    df["data_chiusura"]=pd.to_datetime(df["data_chiusura"], errors="coerce", dayfirst=True)
    df_clienti["data_iscrizione"]=pd.to_datetime(df_clienti["data_iscrizione"], errors="coerce", dayfirst=True)

    #trasformazione dei valori nulli di "valutazione", in maniera da analizzarli meglio
    df["valutazione"]=df["valutazione"].fillna("senza valutazione")

    return df, df_clienti

#attivazione della funzione carica dati
df, df_clienti=carica_dati()

#IMPOSTAZIONI DELLA BARRA LATERALE E DEI FILTRI SU CUI AGIRE

#impostazione immagine e logo startup
st.logo("logo_click@green.jpg", icon_image="icona_C@G.jpg", size=50, icon_size=50)

#creazione di un menù per il rimando ai vari settori creati
with st.sidebar.popover("Vai a ..."): #creazione del pulsante per riquadro a comparsa
    #elencazione dei settori e delle relative key per il collegamento
    st.markdown("[Home](#home-page)")
    st.markdown("[Monitoraggio delle richieste](#monitoraggio-delle-richieste)")
    st.markdown("[Distribuzione delle richieste nel tempo](#distribuzione-delle-richieste-nel-tempo)")
    st.markdown("[Andamento delle richieste nel tempo](#andamento-delle-richieste-nel-tempo)")
    st.markdown("[Andamento delle iscrizioni nel tempo](#andamento-delle-iscrizioni-nel-tempo)")
    st.markdown("[Richieste per servizio](#richieste-per-servizio)")
    st.markdown("[Richieste per fornitore](#richieste-per-fornitore)")
    st.markdown("[Richieste per Regione](#richieste-per-regione)")
    st.markdown("[Situazione delle richieste dei singoli servizi]"
                "(#situazione-delle-richieste-dei-singoli-servizi)")
    st.markdown("[Situazione delle richieste dei singoli fornitori]"
                "(#situazione-delle-richieste-dei-singoli-fornitori)")
    st.markdown("[Situazione delle richieste nelle Regioni](#situazione-delle-richieste-nelle-regioni)")
    st.markdown("[Clienti abituali](#clienti-abituali)")
    st.markdown("[Valutazione delle richieste](#valutazione-delle-richieste)")

#impostazione del titolo della barra laterale
st.sidebar.header("Filtri", icon=":material/filter_alt:", divider="red")

#definizione degli estremi temporali per il filtro periodo selezionato
data_min=pd.to_datetime("01/01/2023", dayfirst=True).date()
data_max=pd.to_datetime("31/12/2025", dayfirst=True).date()

#impostazione del filtro periodo selezionato
intervallo=st.sidebar.date_input("Periodo selezionato :material/calendar_month:",
                                   value=(data_min, data_max),
                                   min_value=data_min,
                                   max_value=data_max,
                                   format="DD/MM/YYYY",
                                   key="intervallo" #necessaria per il rimando al tasto reset
                                   )

#definizione e impostazione del bottone per annullare il filtro periodo selezionato
def reset_filtro():
    st.session_state["intervallo"]=(data_min, data_max)
st.sidebar.button("Reset filtro periodo", on_click=reset_filtro)

#impostazione del filtro stato della richiesta
stato_scelto=st.sidebar.segmented_control("Stato della richiesta :material/check_circle:", 
                             options=sorted(df["stato"].unique()), #valori delle opzioni
                             default=sorted(df["stato"].unique()), #valori selezionati di default
                             selection_mode="multi") #possibilità di multiselezione

#impostazione del filtro tipologia di servizio
servizi_scelti=st.sidebar.multiselect("Tipologia di servizio :material/home_repair_service:",
                                      options=sorted(df["servizio"].unique()), #valori delle opzioni
                                      default=sorted(df["servizio"].unique()) #valori selezionati di default
                                      )

#impostazione del filtro fornitore
operatori_scelti=st.sidebar.multiselect("Fornitore :material/engineering:",
                                        options=sorted(df["tipologia_fornitore"].unique()), #valori delle opzioni
                                        default=sorted(df["tipologia_fornitore"].unique()) #valori selezionati di default
                                        )

#definizione degli estremi per il filtro importo
importo_min=0.0
importo_max=2000.0

#impostazione del filtro importo
intervallo_importi=st.sidebar.slider("Importo :material/euro_symbol:",
                                         value=(importo_min, importo_max),
                                         min_value=importo_min,
                                         max_value=importo_max
                                         )

#impostazione del filtro valutazione
valutazioni_scelte=st.sidebar.pills("Valutazione :material/star_half:",
                                    options=sorted(df["valutazione"].unique()), #valori delle opzioni
                                    default=sorted(df["valutazione"].unique()), #valori selezionati di default
                                    selection_mode="multi" #possibilità di multiselezione
                                    )

#impostazione del filtro regione di appartenenza del cliente
regioni_scelte=st.sidebar.multiselect("Regione di appartenenza del cliente :material/location_on:",
                                        options=sorted(df["regione"].unique()), #valori delle opzioni
                                        default=sorted(df["regione"].unique()) #valori selezionati di default
                                        )

#creazione dataframe da usare per la rappresentazione dei grafici
df_filtro=df[df["stato"].isin(stato_scelto) #per agire sugli stati selezionati
        & df["servizio"].isin(servizi_scelti) #per agire sui servizi selezionati
        & df["tipologia_fornitore"].isin(operatori_scelti) #per agire sulle tipologie di fornitore selezionati
        & df["importo"].fillna(importo_min).between(*intervallo_importi) #per agire sull'intervallo di importo selezionato
        & df["valutazione"].isin(valutazioni_scelte) #per agire sulle valutazioni selezionate 
        & df["regione"].isin(regioni_scelte) #per agire sulle regioni selezionate
        ]

if len(intervallo)==2:  #in questo modo, se viene selezionata solo una data, lo script non entra in errore
    inizio, fine=pd.to_datetime(intervallo[0]), pd.to_datetime(intervallo[1])
    df_filtro=df_filtro[(df["data_inserimento"]>=inizio)&(df["data_inserimento"]<=fine)] #per agire sul periodo selezionato
    df_clienti=df_clienti[(df_clienti["data_iscrizione"]>=inizio)&(df_clienti["data_iscrizione"]<=fine)]

#CONFIGURAZIONE DELLA PARTE ALTA DELLA PAGINA DELLA DASHBOARD

#definizione delle richieste e relativa quantità
n_tot=len(df_filtro)
n_complete=(df_filtro["stato"]=="completata").sum()
n_annullate=(df_filtro["stato"]=="annullata").sum()
n_aperte=n_tot-n_complete-n_annullate

#impostazione delle caselle di monitoraggio
st.subheader("Monitoraggio delle richieste", icon=":material/query_stats:")

cols=st.columns(5, border=True)
with cols[0]:
    st.metric("Totali", f"{n_tot:,}")
with cols[1]:
    st.metric("Completate", f"{n_complete:,}")
with cols[2]:
    st.metric("Annullate", f"{n_annullate:,}")
with cols[3]:
    st.metric("Da completare", f"{n_aperte:,}")
with cols[4]:
    st.metric("Importo totale", f"{df_filtro["importo"].sum():,.2f} €")

#CONFIGURAZIONE DEI GRAFICI

#configurazione di un ciclo if/else che serve a non fare andare in errore la dashboard 

#nel caso in cui un filtro fosse completamente deselezionato
if df_filtro.empty:
    st.warning("## :material/release_alert: Uno dei filtri non ha nessun valore selezionato \n" 
               "### :material/keyboard_double_arrow_right: Controllare la barra laterale dei filtri")

#se i filtri sono selezionati in maniera adeguata, la creazione dei grafici procede come da impostazioni
else:

#impostazione della barra stato rischieste
    st.subheader("Stato delle richieste")

    stati=["completata", "annullata", "da completare"] #scriverle così evita errori e mancanze quando si attiva il filtro "stato"
    colori=["#66de68", "#ff71ce", "#eecd69"]
    conteggi=df_filtro.groupby("stato").size().reindex(stati).to_frame("Richieste").T
    st.bar_chart(conteggi, y_label="numero di richieste", color=colori, horizontal=True)

#impostazione del grafico distribuzione richieste
    st.subheader("Distribuzione delle richieste nel tempo", icon=":material/show_chart:")

    mensile=df_filtro.set_index("data_inserimento").resample("MS").size() #con resample si prendono le date per mese/anno per una più facile lettura del grafico
    mensile.index=mensile.index.strftime("%Y-%m")   #trasformazione dell'indice in testo per una più facile lettura del grafico
    st.line_chart(mensile, color="#1cb446", y_label="numero richieste")

    st.divider()
    
    sx, dx=st.columns(2)

#impostazione del grafico distribuzione richieste
    with sx:
        st.subheader("Andamento delle richieste nel tempo", icon=":material/show_chart:")

        mensile=df_filtro.set_index("data_inserimento").resample("MS").size() #con resample si prendono le date per mese/anno per una più facile lettura del grafico
        richieste=mensile.cumsum()
        richieste.index=richieste.index.strftime("%Y-%m")   #trasformazione dell'indice in testo per una più facile lettura del grafico
        st.line_chart(richieste, color="#ff7e26", y_label="numero di richieste")

#impostazione del grafico andamento iscrizioni
    with dx:
        st.subheader("Andamento delle iscrizioni nel tempo", icon=":material/show_chart:")

        mensile=df_clienti.set_index("data_iscrizione").resample("MS").size() #con resample si prendono le date per mese/anno per una più facile lettura del grafico
        iscritti=mensile.cumsum()
        iscritti.index=iscritti.index.strftime("%Y-%m")   #trasformazione dell'indice in testo per una più facile lettura del grafico
        st.line_chart(iscritti, color="#0086ad", y_label="numero di iscrizioni")

    st.divider()

#impostazione di un dataframe grafico richieste per servizio
    df_rich_serv=( #rielaborazione del df_filtro per ottenere un df apposito da mostrare con st.dataframe
        df_filtro.groupby("servizio")
        .agg(richieste=("servizio", "size"), importo_totale=("importo", "sum"))
        .reset_index()
        .sort_values("richieste", ascending=False)
    )
    df_rich_serv["percentuale"]=df_rich_serv["importo_totale"]/df_rich_serv["importo_totale"].sum()*100

    #impostazione per il dataframe grafico
    st.subheader("Richieste per servizio", icon=":material/document_scanner:")

    st.dataframe(
        df_rich_serv,
        hide_index=True,
        column_config={ #configurazione delle colonne del df da mostrare con st.dataframe
            "servizio": st.column_config.TextColumn("servizio", width=1),
            "richieste": st.column_config.ProgressColumn("richieste",
                                                        max_value=int(df_rich_serv["richieste"].max()),
                                                        format="%d",
                                                        color="#65763b"),
            "importo_totale": st.column_config.NumberColumn("importo totale del servizio",
                                                            format="€ %.2f", width=1),
            "percentuale": st.column_config.NumberColumn("% sull'importo considerato",
                                                        format="%.1f%%", width=1)
                        }
                )

    #suddivisione della porzione visualizzata in 2 colonne
    sinistra, destra=st.columns(2)

    #impostazione di un dataframe grafico richieste per fornitore
    with sinistra:
        df_rich_forn=( #rielaborazione del df_filtro per ottenere un df da mostrare con st.dataframe
            df_filtro.groupby("tipologia_fornitore")["ID_richiesta"]
            .size()
            .reset_index(name="richieste")
            .sort_values("richieste", ascending=False)
        )

        #impostazione per il dataframe grafico
        st.subheader("Richieste per fornitore", icon=":material/document_scanner:")

        st.dataframe(
            df_rich_forn,
            hide_index=True,
            use_container_width=True,
            column_config={
                "tipologia_fornitore": st.column_config.TextColumn("Tipologia fornitore", width="small"),
                "richieste": st.column_config.ProgressColumn("richieste per fornitore",
                                                             max_value=int(df_rich_forn["richieste"].max()),
                                                             format="%d", color="#0f661b")
                            },
                    )

    #impostazione di un dataframe grafico richieste per regione
    with destra:
        df_rich_reg=( #rielaborazione del df_filtro per ottenere un df da mostrare con st.dataframe
                df_filtro.groupby("regione")["ID_richiesta"]
                .size()
                .reset_index(name="richieste")
                .sort_values("richieste", ascending=False)
            )

        #impostazione per il dataframe grafico
        st.subheader("Richieste per Regione", icon=":material/document_scanner:")

        st.dataframe(
            df_rich_reg,
            hide_index=True,
            use_container_width=True,
            column_config={"regione": st.column_config.TextColumn("Regione", width="small"),
                            "richieste": st.column_config.ProgressColumn(
                                "richieste per Regione", max_value=int(df_rich_reg["richieste"].max()),
                                format="%d", color="#80bba1")
                            },
                    )

    #definizione degli stati e dei relativi colori, da utilizzare per i grafici delle richieste
    stati=["completata", "annullata", "da completare"] #scriverli così evita l'errore quando si attiva il filtro
    colori=["#66de68", "#ff71ce", "#eecd69"]

    #impostazione per il grafico a barre richieste/servizi
    st.subheader("Situazione delle richieste dei singoli servizi", icon=":material/bullet_chart:")

    conteggi=(df_filtro.groupby(["servizio", "stato"])
              .size()
              .unstack(fill_value=0)
              .reindex(columns=stati, fill_value=0))
    st.bar_chart(conteggi, color=colori, y_label="numero richieste", horizontal=True)

#impostazione per il grafico a barre richieste/fornitori
    st.subheader("Situazione delle richieste dei singoli fornitori", icon=":material/bullet_chart:")

    conteggi=(df_filtro.groupby(["tipologia_fornitore", "stato"])
              .size()
              .unstack(fill_value=0)
              .reindex(columns=stati, fill_value=0))
    st.bar_chart(conteggi, color=colori, y_label="numero richieste", horizontal=True)

#impostazione per il grafico a barre richieste/regioni
    st.subheader("Situazione delle richieste nelle Regioni", icon=":material/bullet_chart:")

    conteggi=(df_filtro.groupby(["regione", "stato"])
              .size()
              .unstack(fill_value=0)
              .reindex(columns=stati, fill_value=0))
    st.bar_chart(conteggi, color=colori, y_label="numero richieste", horizontal=True)

#impostazione del grafico a barre per i clienti abituali (con almeno 3 richieste nel triennio)
    st.subheader("Clienti abituali (con almeno 3 richieste)", icon=":material/person_pin_circle:", 
                 anchor="clienti-abituali")
    
    conteggi=df_filtro.groupby("ID_cliente").size().rename("richieste")
    st.bar_chart(conteggi[conteggi>=3], y_label="numero richieste", x_label="ID_cliente", sort="-richieste")

#impostazione del grafico a barre valutazione/richieste
    st.subheader("Valutazione delle richieste", icon=":material/star_half:")

    valutazioni=["1 stella", "2 stelle", "3 stelle", "4 stelle", "5 stelle"] #scriverle così evita l'errore quando si attiva il filtro 
    st.bar_chart((df_filtro.groupby("valutazione")
                  .size()
                  .reindex(valutazioni, fill_value=0)
                  .sort_index(ascending=False)), 
                 x_label="valutazione", y_label="numero richieste", horizontal=True, sort=False, color="#f5cf17")

    #impostazione del df_filtro per un consulto completo
    with st.expander("Dettaglio dati completi", icon=":material/database_search:"):
        st.dataframe(df_filtro, use_container_width=True, hide_index=True)

#impostazione pulsante torna su
st.markdown("[Torna su](#home-page)")