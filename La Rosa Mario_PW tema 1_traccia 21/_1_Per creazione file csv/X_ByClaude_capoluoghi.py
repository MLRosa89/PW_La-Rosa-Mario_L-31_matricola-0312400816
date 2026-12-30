import numpy as np

# Shape (107, 2): [capoluogo di provincia, regione]
capoluoghi = np.array([
    # Valle d'Aosta
    ["Aosta", "Valle d'Aosta"],
    # Piemonte
    ["Torino", "Piemonte"], ["Alessandria", "Piemonte"], ["Asti", "Piemonte"],
    ["Biella", "Piemonte"], ["Cuneo", "Piemonte"], ["Novara", "Piemonte"],
    ["Verbania", "Piemonte"], ["Vercelli", "Piemonte"],
    # Lombardia
    ["Milano", "Lombardia"], ["Bergamo", "Lombardia"], ["Brescia", "Lombardia"],
    ["Como", "Lombardia"], ["Cremona", "Lombardia"], ["Lecco", "Lombardia"],
    ["Lodi", "Lombardia"], ["Mantova", "Lombardia"], ["Monza", "Lombardia"],
    ["Pavia", "Lombardia"], ["Sondrio", "Lombardia"], ["Varese", "Lombardia"],
    # Trentino-Alto Adige
    ["Trento", "Trentino-Alto Adige"], ["Bolzano", "Trentino-Alto Adige"],
    # Veneto
    ["Venezia", "Veneto"], ["Belluno", "Veneto"], ["Padova", "Veneto"],
    ["Rovigo", "Veneto"], ["Treviso", "Veneto"], ["Verona", "Veneto"],
    ["Vicenza", "Veneto"],
    # Friuli-Venezia Giulia
    ["Trieste", "Friuli-Venezia Giulia"], ["Gorizia", "Friuli-Venezia Giulia"],
    ["Pordenone", "Friuli-Venezia Giulia"], ["Udine", "Friuli-Venezia Giulia"],
    # Liguria
    ["Genova", "Liguria"], ["Imperia", "Liguria"], ["La Spezia", "Liguria"],
    ["Savona", "Liguria"],
    # Emilia-Romagna
    ["Bologna", "Emilia-Romagna"], ["Ferrara", "Emilia-Romagna"],
    ["Forlì", "Emilia-Romagna"], ["Modena", "Emilia-Romagna"],
    ["Parma", "Emilia-Romagna"], ["Piacenza", "Emilia-Romagna"],
    ["Ravenna", "Emilia-Romagna"], ["Reggio Emilia", "Emilia-Romagna"],
    ["Rimini", "Emilia-Romagna"],
    # Toscana
    ["Firenze", "Toscana"], ["Arezzo", "Toscana"], ["Grosseto", "Toscana"],
    ["Livorno", "Toscana"], ["Lucca", "Toscana"], ["Massa", "Toscana"],
    ["Pisa", "Toscana"], ["Pistoia", "Toscana"], ["Prato", "Toscana"],
    ["Siena", "Toscana"],
    # Umbria
    ["Perugia", "Umbria"], ["Terni", "Umbria"],
    # Marche
    ["Ancona", "Marche"], ["Ascoli Piceno", "Marche"], ["Fermo", "Marche"],
    ["Macerata", "Marche"], ["Pesaro", "Marche"],
    # Lazio
    ["Roma", "Lazio"], ["Frosinone", "Lazio"], ["Latina", "Lazio"],
    ["Rieti", "Lazio"], ["Viterbo", "Lazio"],
    # Abruzzo
    ["L'Aquila", "Abruzzo"], ["Chieti", "Abruzzo"], ["Pescara", "Abruzzo"],
    ["Teramo", "Abruzzo"],
    # Molise
    ["Campobasso", "Molise"], ["Isernia", "Molise"],
    # Campania
    ["Napoli", "Campania"], ["Avellino", "Campania"], ["Benevento", "Campania"],
    ["Caserta", "Campania"], ["Salerno", "Campania"],
    # Puglia
    ["Bari", "Puglia"], ["Barletta", "Puglia"], ["Brindisi", "Puglia"],
    ["Foggia", "Puglia"], ["Lecce", "Puglia"], ["Taranto", "Puglia"],
    # Basilicata
    ["Potenza", "Basilicata"], ["Matera", "Basilicata"],
    # Calabria
    ["Catanzaro", "Calabria"], ["Cosenza", "Calabria"], ["Crotone", "Calabria"],
    ["Reggio Calabria", "Calabria"], ["Vibo Valentia", "Calabria"],
    # Sicilia
    ["Palermo", "Sicilia"], ["Agrigento", "Sicilia"], ["Caltanissetta", "Sicilia"],
    ["Catania", "Sicilia"], ["Enna", "Sicilia"], ["Messina", "Sicilia"],
    ["Ragusa", "Sicilia"], ["Siracusa", "Sicilia"], ["Trapani", "Sicilia"],
    # Sardegna
    ["Cagliari", "Sardegna"], ["Nuoro", "Sardegna"], ["Oristano", "Sardegna"],
    ["Sassari", "Sardegna"], ["Carbonia", "Sardegna"],
])

if __name__ == "__main__":
    print(capoluoghi.shape)  # (107, 2)
    print(capoluoghi[:5])
