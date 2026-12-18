"""Incarichi anonimi e dati aggregati 2022–2026."""

SETTORI = [
    ('Progettazione antincendio', 80), ('Bonus fiscali e Superbonus', 72),
    ('Progettazione impiantistica termotecnica', 54), ('Attestati di prestazione energetica (APE)', 46),
    ('Progettazione impiantistica elettrica', 41), ('Formazione EGE', 33),
    ('Diagnosi energetiche', 31), ('Rilievi con drone', 23), ('Conto Termico e GSE', 19),
    ('Consulenze tecniche CTU e CTP', 17), ('Verifiche impianti', 16),
    ('Contabilizzazione del calore', 15), ('Energy Management e ISO 50001', 14),
    ('Sicurezza sul lavoro e ISO 9001', 5),
]

PA = 'pubblica-amministrazione'
PROGETTI = {
    'caso-centrali-condominiali': (
        'Residenziale', 'Riqualificazione delle centrali termiche condominiali',
        'Oltre 15 condomini in Veneto, Trentino-Alto Adige e Lazio hanno richiesto interventi sulle centrali termiche.',
        'Dalla diagnosi al progetto termotecnico',
        'Abbiamo analizzato i consumi degli edifici e sviluppato i progetti di riqualificazione delle centrali. In un condominio, il lavoro ha incluso anche la direzione dei lavori per la nuova centrale termica.',
        'Collaudi e pratiche ENEA',
        'Gli incarichi comprendevano, a seconda del condominio, il collaudo degli impianti e la gestione delle pratiche ENEA. Il collaudo serve a verificare il funzionamento della centrale rispetto al progetto.',
        'progettazione'),
    'caso-monitoraggio-industriale': (
        'Industria', 'Misure e monitoraggio in uno stabilimento produttivo',
        'Una diagnosi energetica con una campagna di misure ha affiancato le pratiche per gli investimenti di uno stabilimento industriale.',
        'Misurare i consumi dello stabilimento',
        'Abbiamo svolto la diagnosi prevista dal D.Lgs. 102/2014 e progettato il monitoraggio energetico. La campagna di misura descrive i consumi nel periodo osservato. Il progetto di monitoraggio indica come seguirli nel tempo.',
        'Documentare gli investimenti',
        'Abbiamo curato la parte energetica della pratica Transizione 5.0 e l’asseverazione Industria 4.0. Si tratta di due attività distinte, con requisiti e documentazione specifici.',
        'energy-management'),
    'caso-grande-distribuzione': (
        'Grande distribuzione', 'Gestione dell’energia tra magazzino e punti vendita',
        'Per un gruppo della grande distribuzione abbiamo affiancato alla diagnosi energetica un sistema di gestione dell’energia secondo la norma ISO 50001.',
        'Una rete con esigenze diverse',
        'Un magazzino e un punto vendita hanno orari e impianti diversi. Per interpretare i consumi occorre tenere conto delle attività svolte in ciascuna sede. L’incarico ha compreso la diagnosi energetica ai sensi del D.Lgs. 102/2014.',
        'Dalla diagnosi alla gestione continuativa',
        'Abbiamo lavorato all’implementazione del sistema di gestione dell’energia e seguito le pratiche ENEA. Il sistema permette di definire obiettivi, responsabilità e modalità di verifica dei consumi nel tempo.',
        'energy-management'),
    'caso-autorimessa': (
        'Prevenzione incendi', 'Progettazione antincendio per un’autorimessa interrata',
        'Un’autorimessa di oltre 3.000 m² al servizio di un complesso condominiale è stata oggetto di un progetto di prevenzione incendi.',
        'Inquadramento dell’attività',
        'L’autorimessa rientra nell’attività 75.4.C del D.P.R. 151/2011. Per questa categoria, il progetto delle misure di sicurezza antincendio è soggetto alla valutazione dei Vigili del Fuoco.',
        'Esame del progetto',
        'Abbiamo curato la progettazione antincendio e la fase di esame del progetto presso i Vigili del Fuoco. In questa fase si valutano le soluzioni previste prima di procedere con i lavori.',
        'consulenza'),
    'caso-fotovoltaico-comunale': (
        'Pubblica amministrazione', 'Fotovoltaico sugli edifici comunali',
        'Nel 2025 abbiamo progettato impianti fotovoltaici per edifici di proprietà comunale.',
        'Produzione e consumi diurni',
        'Per un Comune, il potenziale di una copertura dipende anche da quando l’edificio utilizza energia. A parità di produzione solare, gli orari di apertura e le attività ospitate incidono sulla quota di energia utilizzabile sul posto.',
        'Il ruolo della progettazione',
        'Il nostro incarico ha riguardato la progettazione degli impianti. Per valutare in seguito l’autoconsumo effettivo, occorre confrontare le misure di produzione e di consumo negli stessi intervalli di tempo.',
        PA),
    'caso-scuole': (
        'Istruzione', 'Diagnosi energetiche nelle scuole primarie',
        'Abbiamo svolto diagnosi energetiche per edifici scolastici comunali, tra cui scuole primarie.',
        'Leggere i consumi secondo il calendario scolastico',
        'Una scuola alterna giornate di lezione e periodi di chiusura. Confrontare gli orari degli impianti con quelli di utilizzo degli spazi aiuta a individuare i consumi da approfondire durante le ore di inattività.',
        'La diagnosi a supporto del Comune',
        'Tra gli incarichi figura una diagnosi del 2025 per una scuola primaria, con riferimento al D.Lgs. 102/2014 e alla norma UNI CEI EN 16247. La diagnosi offre all’ufficio tecnico una base per valutare le priorità di intervento.',
        PA),
}
