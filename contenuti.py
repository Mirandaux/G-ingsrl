"""Contenuti delle pagine, a partire dai wireframe G&Ing."""

SERVIZI = {
    'consulenza': ('Consulenza', 'Analisi e supporto tecnico per scegliere come migliorare l’efficienza energetica di edifici e impianti.'),
    'progettazione': ('Progettazione', 'Progettiamo edifici e impianti con attenzione all’efficienza energetica e alle fonti rinnovabili.'),
    'direzione-dei-lavori': ('Direzione dei lavori', 'Coordiniamo e controlliamo i lavori in cantiere secondo le attività previste dall’incarico.'),
    'energy-management': ('Energy Management', 'Analisi dei consumi, monitoraggio energetico e supporto tecnico e amministrativo.'),
    'formazione': ('Formazione', 'Esercitazioni per esperti in gestione dell’energia sulla misura dei risparmi e sui consumi degli impianti di aria compressa.'),
    'rilievi-drone': ('Rilievi tramite drone', 'Come richiedere riprese aeree di coperture e cantieri e quali informazioni fornire per documentare le fasi dei lavori.'),
}

DESTINATARI = [
    ('Privati e condomìni', 'Ti aiutiamo a valutare come migliorare l’efficienza energetica della tua abitazione o del tuo condominio, attraverso consulenza e progettazione su misura.'),
    ('Aziende', 'Analizziamo consumi e impianti per individuare opportunità di efficienza e orientare gli investimenti.'),
    ('Pubblica Amministrazione', 'Affianchiamo gli uffici tecnici nella valutazione e nel coordinamento degli interventi di miglioramento energetico.'),
]

METODO = [
    ('Raccogliamo i dati', 'Esaminiamo i consumi e le informazioni su impianti, attività e orari di funzionamento. I documenti necessari vengono individuati in base al contesto.'),
    ('Analizziamo dove si consuma', 'Elaboriamo il modello energetico e lo confrontiamo con i dati disponibili, distinguendo stime e misure.'),
    ('Valutiamo le opportunità', 'Individuiamo i possibili interventi e ne stimiamo benefici energetici, investimento e tempo di ritorno.'),
]

PAGINE = {
    'progettazione': [
        ('Progettazione impianti', [
            ('Impianti termici', 'Progettiamo impianti di riscaldamento e raffrescamento valutando fabbisogni, costi di gestione ed efficienza.'),
            ('Impianti elettrici', 'Progettiamo impianti elettrici e fotovoltaici per edifici residenziali, commerciali e industriali.'),
        ]),
        ('Progetti energetici', [
            ('Energie rinnovabili', 'Valutiamo il contributo delle fonti rinnovabili in relazione ai fabbisogni dell’edificio e alle caratteristiche del sito.'),
            ('Progetti per il risparmio energetico', 'Progettiamo interventi su fabbricati civili, industriali, rurali e ad uso collettivo per migliorarne l’efficienza energetica.'),
        ]),
        ('Progetti architettonici', [
            ('Nuove costruzioni', 'Integriamo involucro e impianti nella progettazione per contenere i fabbisogni energetici.'),
            ('Ristrutturazioni', 'Partiamo dalle condizioni dell’edificio e dalle esigenze del committente per definire l’intervento.'),
            ('Verifiche e asseverazioni', 'Valutiamo gli aspetti tecnici ed economici della riqualificazione e le asseverazioni pertinenti all’intervento.'),
        ]),
    ],
    'direzione-dei-lavori': [
        ('Coordinamento e controllo tecnico', [
            ('Controllo in cantiere', 'Verifichiamo la rispondenza delle opere alle previsioni progettuali secondo l’incarico.'),
            ('Controllo in opera', 'Seguiamo lo stato di avanzamento e documentiamo gli esiti delle verifiche.'),
            ('Misura e contabilità lavori', 'Rileviamo le quantità e curiamo la documentazione contabile prevista dall’incarico.'),
        ]),
    ],
    'energy-management': [
        ('Come funziona', [
            ('Analisi energetica', 'Ricostruiamo il quadro dei consumi a partire dai dati disponibili.'),
            ('Monitoraggio', 'Definiamo quali dati raccogliere e quali indicatori seguire nel tempo.'),
            ('Piano di miglioramento', 'Mettiamo a confronto gli interventi e affianchiamo l’organizzazione nel seguirne gli effetti.'),
        ]),
    ],
    'formazione': [
        ('Approfondimenti per esperti in gestione dell’energia', [
            ('Gestione dell’energia', 'Metodi per leggere i consumi e valutare gli interventi di efficienza.'),
            ('Aggiornamento professionale', 'Approfondimenti sui temi dell’energia e dell’efficienza energetica.'),
            ('Video e approfondimenti', 'Scrivici per informazioni sui contenuti disponibili su YouTube.'),
        ]),
    ],
    'rilievi-drone': [
        ('A supporto delle attività in cantiere', [
            ('Rilievi', 'Le riprese aeree aiutano a osservare il contesto e a documentare le condizioni del sito.'),
            ('Documentazione', 'Le immagini possono documentare le diverse fasi di un intervento.'),
        ]),
    ],
}

RINNOVABILI = [
    ('Per la casa', 'Fotovoltaico, pompe di calore e soluzioni per l’autoconsumo possono essere valutati in base alle caratteristiche dell’abitazione.'),
    ('Per l’azienda', 'Impianti solari e altre soluzioni rinnovabili possono integrare i fabbisogni produttivi. La scelta dipende dai profili di consumo e dal sito.'),
    ('Per la Pubblica Amministrazione', 'Valutiamo l’integrazione delle fonti rinnovabili negli edifici pubblici e il contributo agli obiettivi di riduzione delle emissioni.'),
]
