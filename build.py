"""Genera il sito statico in dist/ usando la libreria standard di Python."""

from html import escape
from pathlib import Path
from shutil import copytree
from urllib.parse import urlencode, quote

from progetti import PA, PROGETTI, SETTORI
from grafici import consumi, fasce, temperatura
from contenuti import DESTINATARI, METODO, PAGINE, RINNOVABILI, SERVIZI

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
EMAIL = 'info@g-ingsrl.com'
LINKS = [('chi-siamo', 'Chi siamo'), ('sostenibilita', 'Sostenibilità'), ('contatti', 'Contatti')]
SITE = 'G&Ing · Green Engineering'


def link(slug, label, css='', active=None):
    path = f'{slug}.html' if slug else 'index.html'
    current = ' aria-current="page"' if slug == active else ''
    return f'<a class="{css}" href="{path}"{current}>{escape(label)}</a>'


def button(slug, label):
    return link(slug, label, 'button')


def mail(subject, body=''):
    query = urlencode({'subject': subject, 'body': body}, quote_via=quote)
    return escape(f'mailto:{EMAIL}?{query}', quote=True)


def logo():
    return '<img src="assets/logo.webp" width="740" height="192" alt="G&amp;Ing S.r.l. Green Engineering">'


def header(active):
    pages = ''.join(link(slug, title, active=active) for slug, title in [
        *LINKS[:2], ('casi-studio', 'Risultati ottenuti'), LINKS[2],
    ])
    services = ''.join(link(slug, title, active=active) for slug, (title, _) in SERVIZI.items())
    services += link('diagnosi-energetica', 'Diagnosi energetica', active=active)
    return f'''<a class="skip" href="#contenuto">Vai al contenuto</a>
<header class="shell">
  <div class="masthead">
    <a class="masthead-brand" href="index.html" aria-label="G&amp;Ing, homepage">{logo()}</a>
    <nav class="primary-nav" aria-label="Società"><details class="dropdown"><summary>Servizi</summary><div>{services}</div></details>{pages}</nav>
    <div class="dock"><a class="shortcut" href="#navigazione-footer">Servizi</a><a class="menu-trigger menu-control" href="#navigazione-footer">Menu <span class="menu-icon" aria-hidden="true"></span></a></div>
  </div>
  <dialog class="mobile-dialog" id="menu-mobile" aria-labelledby="titolo-menu">
    <div class="mobile-dialog-head">
      <h2 id="titolo-menu">Navigazione</h2>
      <form method="dialog"><button class="menu-control" type="submit" autofocus>Chiudi <span class="menu-icon close-icon" aria-hidden="true"></span></button></form>
    </div>
    <div class="mobile-dialog-inner">
      <nav class="mobile-nav" aria-label="Navigazione principale">
        <details>
          <summary>Servizi</summary>
          <div class="mobile-services">{services}</div>
        </details>
        {pages}
      </nav>
    </div>
  </dialog>
</header>'''


def footer():
    services = ''.join(link(slug, title) for slug, (title, _) in SERVIZI.items())
    company = ''.join(link(slug, title) for slug, title in [*LINKS, ('casi-studio', 'Risultati ottenuti')])
    return f'''<footer class="footer"><div class="inner">
  <div class="footer-grid" id="navigazione-footer" tabindex="-1">
    <div><a href="index.html" aria-label="G&amp;Ing, homepage">{logo()}</a><p>Consulenza, progettazione ed Energy Management per la transizione energetica.</p></div>
    <div><h2>Servizi</h2>{services}{link('diagnosi-energetica', 'Diagnosi energetica')}</div>
    <div><h2>G&amp;Ing S.r.l.</h2>{company}</div>
    <div><h2>Contatti</h2><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+393476509321">347 6509321</a><p>Via S. Altmann, 9<br>39100 Bolzano (BZ)</p></div>
  </div>
  <div class="legal"><span>P. IVA 03146500214 · REA BZ-236011</span><span>Cap. Soc. € 10.000,00 i.v.</span><span>© G&amp;Ing S.r.l.</span></div>
</div></footer>'''


def cards(items, css=''):
    entries = ''.join(f'<div><h3>{escape(title)}</h3><p>{escape(body)}</p></div>' for title, body in items)
    return f'<div class="cards {css}">{entries}</div>'


def section(title, body, css='', section_id=''):
    attr = f' id="{section_id}"' if section_id else ''
    return f'<section class="section {css}"{attr}><div class="inner"><h2>{escape(title)}</h2>{body}</div></section>'


def intro(title, desc, action=''):
    return f'''<section class="intro shell"><div class="inner">
      <h1>{escape(title)}</h1><p class="lead">{escape(desc)}</p>{action}
    </div></section>'''


def cta(title='Parliamo del tuo progetto'):
    return section(title, '<p>Descrivici il contesto, il servizio che ti interessa e gli obiettivi dell’intervento.</p>'
                   + button('contatti', 'Contattaci'), 'callout')


def home_services():
    entries = ''.join(
        f'''<li><a href="{slug}.html">
          <div><h3>{escape(title)}</h3><p>{escape(body)}</p></div>
          <span class="service-arrow" aria-hidden="true"></span>
        </a></li>'''
        for slug, (title, body) in SERVIZI.items()
    )
    return f'''<section class="home-services" aria-labelledby="titolo-servizi"><div class="inner">
      <h2 id="titolo-servizi">I nostri servizi</h2>
      <div class="service-index">
        <div class="service-photo"><img src="assets/servizi-fotovoltaico.webp"
          alt="" width="960" height="1200" loading="lazy" decoding="async"></div>
        <ul>{entries}</ul>
      </div>
    </div></section>'''


def home():
    features = cards([
        ('Progettazione green', 'Efficienza energetica e attenzione all’impatto ambientale.'),
        ('Competenze trasversali', 'Un interlocutore per esigenze tecniche diverse.'),
        ('Supporto tecnico', 'Ti affianchiamo dalla valutazione alla progettazione.'),
    ], 'home-features')
    hero = f'''<section class="hero">
      <div class="hero-copy">
        <h1>Progettiamo la transizione <em>energetica.</em></h1>
        <p class="lead">Consulenza, progettazione ed Energy Management per migliorare l’efficienza energetica e ridurre l’impatto ambientale.</p>
        <div class="hero-actions">
          <a class="button" href="#titolo-servizi">Esplora i servizi <span aria-hidden="true">↓</span></a>
          {link('contatti', 'Contattaci', 'hero-more')}
        </div>
      </div>
      <div class="feature-wrap">{features}</div>
      <div class="hero-image"><img src="assets/paesaggio.webp" alt="" width="1672" height="941" fetchpriority="high"></div>
    </section>'''
    featured_case = f'''<section class="home-case" aria-labelledby="home-case-title">
      <div class="inner">
        <div class="home-case-copy">
          {link('casi-studio', 'Risultati ottenuti', 'case-index-link')}
          <h2 id="home-case-title">Quanto si può risparmiare sull’aria compressa?</h2>
          <p class="home-case-number"><strong>36.344</strong> <span>kWh/anno</span></p>
          <p>Il risparmio stimato dalla diagnosi per la sostituzione di due compressori in un sito produttivo.</p>
          {button('caso-diagnosi-industriale', 'Leggi il caso studio')}
        </div>
        <figure class="home-case-chart">
          <figcaption>Consumo stimato dei compressori interessati</figcaption>
          <dl>
            <div>
              <dt>Due compressori esistenti</dt><dd>242.296 kWh/anno
                <span class="case-chart-bar" aria-hidden="true"></span>
              </dd>
            </div>
            <div>
              <dt>Un nuovo compressore</dt><dd>205.952 kWh/anno
                <span class="case-chart-bar" aria-hidden="true"></span>
              </dd>
            </div>
          </dl>
        </figure>
      </div>
    </section>'''
    return ''.join([
        hero,
        """<ul class="inner totals" aria-label="G&amp;Ing in numeri">
          <li><strong>700+</strong> Commesse dal 2022</li>
          <li><strong>80</strong> Pratiche di prevenzione incendi</li>
          <li><strong>45+</strong> Diagnosi energetiche</li>
          <li><strong>10+</strong> Enti pubblici serviti</li>
        </ul>""",
        section('Cosa facciamo', '<p>Consulenza e progettazione per nuove costruzioni e ristrutturazioni.</p>'
                + cards(DESTINATARI, 'audiences')),
        home_services(),
        featured_case,
        section('Conosciamoci', '<p>Due esperti in gestione dell’energia.</p>'
                + cards([('Stefano Chilese', 'Esperto in gestione dell’energia.'),
                         ('Stefano Zerbato', 'Esperto in gestione dell’energia.')], 'panels')
                + button('chi-siamo', 'Chi siamo')),
        section('Efficienza nella Pubblica Amministrazione',
                '<p>Affianchiamo gli uffici tecnici nel controllo, nella rendicontazione e nel coordinamento degli interventi di miglioramento energetico.</p>'
                + pa_button()),
        section('Diagnosi energetica', '<p>Analisi dei consumi per aziende, terziario, grandi edifici con uffici e Pubblica Amministrazione.</p>'
                + button('diagnosi-energetica', 'Scopri la diagnosi energetica'), 'band'),
        cta(),
    ])


def diagnosi():
    return ''.join([
        intro('Diagnosi energetica', 'Comprendi i consumi e valuta le priorità di intervento.',
              button('contatti', 'Parliamo della tua diagnosi energetica')),
        section('A chi si rivolge',
                '<p>La diagnosi si rivolge ad aziende, edifici del terziario, grandi edifici con uffici e Pubblica Amministrazione. Analizziamo consumi, impianti e modalità di funzionamento per orientare le scelte di intervento.</p>' + pa_button()),
        section('Come lavoriamo', cards(METODO, 'panels'), 'soft'),
        section('Cosa ricevi', cards([
            ('Quadro dei consumi e dei costi', 'Una lettura di come viene utilizzata l’energia e delle voci che incidono maggiormente.'),
            ('Grafici e indicatori', 'Andamenti, distribuzione dei consumi e relazioni con l’attività svolta.'),
            ('Valutazione degli interventi', 'Investimento, risparmio atteso e tempo di ritorno, con ipotesi e limiti della stima.'),
            ('Indicazioni sul monitoraggio', 'I dati da raccogliere per approfondire o seguire i consumi nel tempo.'),
        ], 'panels') + fasce()),
        section('Quanto consumi anche quando tutto sembra spento?', '''
          <p>Una parte dei consumi energetici può passare inosservata. Apparecchiature sempre alimentate, impianti che si attivano fuori orario e regolazioni inefficienti possono incidere significativamente sulla bolletta.</p>
          <p>Attraverso campagne di misura e analisi delle curve di carico individuiamo questi comportamenti e definiamo le verifiche più utili per intervenire.</p>'''
          + button('caso-residenziale', 'Leggi il caso residenziale'), 'soft'),
        section('Un esempio industriale', '<p>Scopri come si passa dai dati di consumo alla valutazione tecnico-economica di un possibile intervento.</p>'
                + button('caso-diagnosi-industriale', 'Leggi l’esempio'), 'band'),
        cta('Parliamo della tua diagnosi energetica'),
    ])


def pa_button():
    return button(PA, 'Servizi per la Pubblica Amministrazione')


def sector_chart():
    maximum = max(value for _, value in SETTORI)
    bars = ''.join(f'<li><span>{escape(label)}</span><i style="width:{value/maximum:.2%}"></i><b>{value}</b></li>'
                   for label, value in SETTORI)
    return section('Commesse per settore · 2022–2026',
                   '<p>Il grafico riporta le sole commesse classificate per settore. Le 31 commesse di diagnosi energetica sono conteggiate per incarico. Il dato in homepage indica il numero di diagnosi.</p>'
                   + f'<ul class="sectors">{bars}</ul>')


def about():
    return ''.join([
        intro('Chi siamo', 'G&amp;Ing è una società di ingegneria specializzata nell’efficienza energetica degli edifici e dei processi produttivi, nella progettazione degli impianti tecnologici e nella prevenzione incendi.',
              '<p>Dal 2022 abbiamo gestito oltre 700 commesse, accompagnando i nostri clienti dall’analisi preliminare alla progettazione, fino alla direzione dei lavori e al collaudo.</p>'
              '<p>Lavoriamo prevalentemente in Veneto, Trentino-Alto Adige e Lombardia.</p>'
              '<a class="button" href="#team">Conosci il team</a>'),
        section('Conosciamoci', cards([('Stefano Chilese', 'Esperto in gestione dell’energia.'),
                   ('Stefano Zerbato', 'Esperto in gestione dell’energia.')], 'panels'), section_id='team'),
        section('I nostri punti di forza', cards([
            ('Gestione dell’energia', 'Integriamo analisi dei consumi e progettazione nelle valutazioni tecniche.'),
            ('Coordinamento tecnico', 'Affianchiamo i committenti nello sviluppo dei progetti e nel controllo dei lavori.'),
            ('Competenze trasversali', 'Coinvolgiamo le competenze necessarie in base alle caratteristiche dell’incarico.'),
        ]), 'soft'),
        sector_chart(),
        section('Progettazione green', '<p>Consideriamo fabbisogni, impianti e fonti rinnovabili per contenere l’impatto degli interventi.</p>'
                + button('sostenibilita', 'Come lavoriamo')),
        cta(),
    ])


def sustainability():
    return ''.join([
        intro('Sostenibilità', 'Le scelte con cui riduciamo l’impatto ambientale del nostro lavoro.'),
        section('Come lavoriamo', cards([
            ('Lavoro da remoto', 'Organizziamo il lavoro da remoto per ridurre gli spostamenti quotidiani.'),
            ('Documentazione digitale', 'Condividiamo i documenti in digitale e usiamo la carta dove serve, per esempio in cantiere.'),
            ('Efficienza energetica', 'Valutiamo fabbisogni e modalità di utilizzo per individuare dove intervenire.'),
            ('Fonti rinnovabili', 'Consideriamo il loro contributo quando progettiamo edifici e impianti.'),
        ], 'panels')),
        cta(),
    ])


def contact():
    body = 'Buongiorno,\n\nOrganizzazione o nominativo:\nServizio di interesse:\nLocalità e tipo di edificio o impianto:\nObiettivo e informazioni disponibili:\nRecapito:\n'
    return f'''<section class="contact-intro shell"><div class="inner contact-grid">
      <div><h1>Contattaci</h1><p class="lead">Raccontaci di cosa hai bisogno. Valuteremo con te come impostare il progetto.</p>
      <h2>Cosa scriverci</h2><p>Indica il servizio, la località, il tipo di edificio o impianto e il tuo obiettivo. Se disponibili, aggiungi una breve descrizione dei consumi o degli elaborati tecnici.</p>
      <p>Ti ricontatteremo per chiarire il contesto, concordare eventuali documenti e definire il prossimo passo.</p>
      <a class="button" href="{mail('Richiesta informazioni – G&Ing', body)}">Prepara un’e-mail</a></div>
      <img src="assets/logo-verticale.webp" width="592" height="613" alt="G&amp;Ing S.r.l. Green Engineering">
    </div></section>
    <section class="contact-band"><div class="contact-card">
      <h2>Dove ci trovi</h2><p>Lavoriamo da remoto. Per nuove richieste preferiamo l’e-mail.</p>
      <div class="contact-links"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:+393476509321">347 6509321</a></div>
    </div></section>'''


def residential_case():
    return ''.join([
        intro('Perché un appartamento consuma così tanta energia?',
              'Un appartamento presenta consumi elettrici particolarmente elevati. Per comprenderne le cause abbiamo analizzato l’andamento della potenza assorbita, confrontando due campagne di misura effettuate in estate e in autunno.',
              link('casi-studio', '← Torna ai risultati ottenuti')),
        section('I risultati dell’analisi', """
          <dl class="residential-data">
            <div><dt>Consumo totale dal 6 al 20 novembre 2026</dt><dd>567,2 kWh</dd></div>
            <div><dt>Consumo medio nelle 13 giornate complete</dt><dd>40,4 kWh/giorno</dd></div>
            <div><dt>Assorbimento notturno tipico in assenza del carico ciclico</dt><dd>0,81 kW</dd></div>
            <div><dt>Potenza associata al carico ciclico anomalo</dt><dd>1,88 kW</dd></div>
          </dl>""" + consumi(), 'soft'),
        section('Le indicazioni emerse', """
          <p>L’analisi ha permesso di distinguere un assorbimento permanente da un carico che si attiva ripetutamente durante la giornata e la notte. Il confronto con le temperature esterne ha inoltre evidenziato comportamenti differenti tra estate e autunno, consentendo di indirizzare le verifiche sugli impianti e sulle apparecchiature.</p>"""
          + button('energy-management', 'Consumi e temperatura esterna')),
        cta('Parliamo della tua diagnosi energetica'),
    ])


def project_links(slugs):
    return '<div class="cards panels">' + ''.join(
        f'<article data-sector="{escape(PROGETTI[key][0])}"><p>{escape(PROGETTI[key][0])}</p><h3>{link(key, PROGETTI[key][1])}</h3>'
        f'<p>{escape(PROGETTI[key][2])}</p></article>' for key in slugs) + '</div>'


def project_page(slug):
    sector, title, lead, heading, body, second, detail, related = PROGETTI[slug]
    action = pa_button() if related == PA else button(related, SERVIZI[related][0])
    return ''.join([
        intro(title, lead, '<a href="casi-studio.html#incarichi">← Tutti gli incarichi</a>'),
        section(heading, f'<p>{body}</p>', 'soft'),
        section(second, f'<p>{detail}</p>' + action),
        cta(),
    ])


def public_sector():
    return ''.join([
        intro('Ingegneria per la Pubblica Amministrazione',
              'Affianchiamo gli enti pubblici nella riqualificazione energetica e impiantistica del patrimonio immobiliare, dalla diagnosi degli edifici alla progettazione degli interventi, fino alla gestione delle pratiche di incentivazione.',
              '<p>Abbiamo maturato esperienza su edifici scolastici, biblioteche, impianti sportivi ed edifici comunali.</p>'),
        section('Supporto agli uffici tecnici', cards([
            ('Diagnosi e certificazione', 'Analizziamo i consumi degli edifici e redigiamo attestati di prestazione energetica.'),
            ('Progettazione e direzione lavori', 'Seguiamo la progettazione degli impianti e il coordinamento tecnico degli interventi.'),
            ('Conto Termico', 'Assistiamo gli enti nella preparazione delle pratiche e nella prenotazione degli incentivi presso il GSE.'),
        ], 'panels'), 'soft'),
        section('Edifici comunali e scuole', project_links(k for k, v in PROGETTI.items() if v[-1] == PA)),
        cta('Parliamo del tuo edificio pubblico'),
    ])


def portfolio():
    options = ''.join(f'<option>{escape(v[0])}</option>' for v in PROGETTI.values())
    return section('Altri incarichi',
                   f'<label hidden id="sector-filter">Settore <select><option value="">Tutti i settori</option>{options}</select></label>'
                   + project_links(PROGETTI) + pa_button()
                   + '<script src="assets/settori.js" defer></script>', section_id='incarichi')


def cases():
    return ''.join([
        intro('Risultati ottenuti', 'Ogni intervento parte da una domanda concreta. Dove si concentra il consumo di energia? Quali anomalie incidono sui costi? Quali investimenti conviene valutare?',
              '<p>Attraverso misurazioni e analisi energetiche aiutiamo aziende e privati a individuare le opportunità di miglioramento e a prendere decisioni consapevoli.</p>'),
        section('Individuazione di consumi anomali in un appartamento',
                '<p><strong>40,4 kWh/giorno</strong> di consumo medio misurato nelle 13 giornate complete di monitoraggio.</p>'
                + consumi() + button('caso-residenziale', 'Leggi il caso residenziale')),
        section('Efficientamento della centrale di aria compressa',
                '<p><strong>36.344 kWh/anno</strong> di risparmio stimato per la sostituzione di due compressori in un sito produttivo. La diagnosi del 2024 ha valutato anche i costi e i tempi di ritorno dell’intervento.</p>'
                + button('caso-diagnosi-industriale', 'Leggi il caso industriale'), 'soft'),
        portfolio(),
        section('Domande frequenti', '''<div class="faq">
          <details><summary>A chi si rivolge la diagnosi energetica?</summary><p>Ad aziende, terziario, grandi edifici con uffici e Pubblica Amministrazione.</p></details>
          <details><summary>Quali informazioni sono utili per iniziare?</summary><p>Indica la località, il contesto dell’intervento, il servizio di interesse e l’obiettivo. Puoi aggiungere le informazioni che hai già a disposizione.</p></details>
          <details><summary>Come si leggono i risparmi di un intervento proposto?</summary><p>In fase di valutazione, i risparmi sono stime basate su ipotesi tecniche ed economiche. I risultati effettivi richiedono verifiche successive all’intervento.</p></details>
        </div>'''),
        cta(),
    ])


def case_detail():
    return ''.join([
        intro('Diagnosi energetica in un sito produttivo',
              'Dalle curve di carico alla valutazione di un intervento sulla centrale di aria compressa.',
              link('casi-studio', '← Torna ai risultati ottenuti')),
        section('Il contesto', """
          <p>Nel 2024 un sito produttivo ha svolto una diagnosi energetica volontaria per capire dove si concentravano i consumi e quali interventi meritavano un approfondimento. L’analisi ha utilizzato i dati di consumo 2021–2023 e ha preso il 2023 come anno di riferimento per la valutazione.</p>
        """),
        section('Come è stata condotta l’analisi', cards([
            ('Raccolta dei dati', 'La diagnosi ha incrociato le bollette di elettricità e gas, le curve di carico disponibili, le potenze dei macchinari e gli orari raccolti con il responsabile tecnico.'),
            ('Lettura delle curve di carico', 'Le curve hanno evidenziato un assorbimento anche fuori dagli orari di produzione, legato in parte ai compressori e al raffreddamento delle apparecchiature. Il profilo orario annuale è stato ricostruito usando i dati disponibili.'),
            ('Verifica del modello', 'Il modello ha stimato i consumi per uso finale, in assenza di misure dirette sui singoli impianti. Il consumo elettrico annuo calcolato è risultato del 4,6% inferiore al valore di riferimento del rapporto.'),
        ], 'panels'), 'soft'),
        section('L’intervento proposto', """
          <p>La diagnosi ha valutato la sostituzione di due compressori esistenti con una sola unità. Per stimare il beneficio, il rapporto ha ipotizzato una riduzione del 15% sui consumi dei due compressori interessati.</p>
          <table class="case-comparison">
            <caption>Consumo elettrico annuo stimato delle unità interessate</caption>
            <thead><tr><th scope="col">Scenario</th><th scope="col">kWh/anno</th></tr></thead>
            <tbody>
              <tr><th scope="row">Due compressori esistenti</th><td>242.296</td></tr>
              <tr><th scope="row">Un nuovo compressore</th><td>205.952</td></tr>
            </tbody>
          </table>
          <p>La differenza è di 36.344 kWh/anno, pari a circa il 3,8% del consumo stimato dell’intera centrale di aria compressa.</p>
        """),
        section('La simulazione economica', """
          <dl class="case-estimates">
            <div><dt>Investimento previsto</dt><dd>52.500 €</dd></div>
            <div><dt>Risparmio annuo stimato</dt><dd>8.359 €</dd></div>
            <div><dt>Tempo di ritorno semplice</dt><dd>6,3 anni</dd></div>
          </dl>
          <p>La simulazione include l’installazione, usa il costo elettrico storico di 0,23 €/kWh e assume incentivi pari a zero. I valori si riferiscono allo scenario studiato nel 2024.</p>
        """, 'band'),
        section('Cosa verificare prima di investire', """
          <p>Il rapporto propone di misurare i consumi della centrale e di svolgere una campagna di ricerca delle perdite sulla rete di aria compressa. Queste verifiche aiutano a dimensionare l’intervento e a validarne le ipotesi. Il risparmio effettivo si può determinare con misure dopo l’eventuale realizzazione.</p>
          <p class="case-source">Fonte: diagnosi energetica industriale volontaria, 13 novembre 2024, pagine PDF 13, 35, 47, 49 e 63–65. Sintesi in forma anonima.</p>
        """ + button('diagnosi-energetica', 'Scopri la diagnosi energetica')),
        section('Interventi attuati e risultati',
                '<p>Sezione in aggiornamento. Qui riporteremo gli interventi effettivamente realizzati e gli eventuali risultati misurati.</p>', 'case-pending'),
        cta('Parliamo della tua diagnosi energetica'),
    ])


SERVICE_TITLES = {
    'consulenza': 'Consulenza energetica per edifici e impianti',
    'progettazione': 'Progettazione di edifici e impianti efficienti',
    'direzione-dei-lavori': 'Direzione dei lavori e verifiche in cantiere',
    'energy-management': 'Energy Management e monitoraggio dei consumi',
    'formazione': 'Formazione per esperti in gestione dell’energia',
    'rilievi-drone': 'Rilievi tramite drone per i cantieri',
}


def service(slug):
    sections = [intro(SERVICE_TITLES[slug], SERVIZI[slug][1])]
    if slug == 'consulenza':
        sections.append(section('Da dove partire?', f"""
        <div class="faq">
          <details open><summary>La bolletta è aumentata. Consumo di più?</summary>
          <p>Confronta i kWh di due periodi di pari durata e il costo medio per kWh. Se i consumi sono stabili, verifica le condizioni di fornitura prima di valutare un intervento sugli impianti.</p></details>
          <details><summary>Devo scegliere tra più interventi</summary>
          <p>Metti a confronto investimento, risparmio annuo atteso e tempi di fermo. Una diagnosi aiuta a stimare il contributo di ciascun impianto ai consumi.</p>
          {link('diagnosi-energetica', 'Come funziona la diagnosi energetica')}</details>
          <details><summary>Seguo un progetto per un ente pubblico</summary>
          <p>Affianchiamo gli uffici tecnici e il RUP nelle attività di valutazione, coordinamento e rendicontazione previste dall’incarico.</p></details>
        </div>"""))
        sections.append(section('Per chi lavoriamo', cards(DESTINATARI, 'panels') + pa_button(), 'soft'))
    elif slug == 'progettazione':
        sections.append(section('Nuova costruzione o riqualificazione?', """
        <table class="comparison"><thead><tr><th>Nuova costruzione</th><th>Riqualificazione</th></tr></thead>
        <tbody><tr><td>Studiamo orientamento, ombre e destinazione degli spazi.</td><td>Partiamo dai consumi storici e dai vincoli dell’edificio esistente.</td></tr>
        <tr><td>Dimensioniamo insieme involucro e impianti in base al fabbisogno previsto.</td><td>Valutiamo come l’isolamento modifica la potenza richiesta al nuovo impianto.</td></tr></tbody></table>"""))
        for heading, items in PAGINE[slug]:
            sections.append(section(heading, cards(items, 'panels'), 'soft'))
    elif slug == 'direzione-dei-lavori':
        sections.append(section('Le verifiche nelle fasi del cantiere', """
        <ol class="phases">
          <li><h3>Prima della posa</h3><p>Confrontiamo le schede dei materiali con le specifiche di progetto e individuiamo i punti da controllare prima che vengano coperti.</p></li>
          <li><h3>Durante i lavori</h3><p>Verifichiamo la posa in opera. Per esempio, controlliamo la continuità dell’isolamento nei raccordi tra pareti e serramenti.</p></li>
          <li><h3>Alla consegna</h3><p>Verifichiamo le correzioni richieste e confrontiamo la documentazione finale con quanto realizzato.</p></li>
        </ol><p>Quando l’incarico comprende la contabilità dei lavori, rileviamo le quantità eseguite e documentiamo lo stato di avanzamento.</p>"""))
    elif slug == 'formazione':
        sections.append(section('Esercitazione · Due compressori da sostituire', f"""
        <p>Un’azienda valuta la sostituzione di due compressori. Come distingueresti il risparmio dovuto alle nuove macchine da quello legato a un calo della produzione?</p>
        <div class="faq"><details><summary>Confronta la tua risposta</summary>
        <p>Misura i kWh assorbiti per metro cubo di aria erogata a parità di pressione. Confronta periodi con profili di carico simili e verifica se sono cambiate le perdite della rete.</p>
        <p>Nel caso industriale il risparmio stimato è di 36.344 kWh all’anno. Quali misure raccoglieresti per verificarlo?</p></details></div>
        {button('caso-diagnosi-industriale', 'Esamina il caso industriale')}"""))
    elif slug == 'rilievi-drone':
        request = mail('Richiesta di rilievo con drone', 'Località e area interessata: \nObiettivo delle riprese: \nPeriodo e vincoli di accesso: ')
        sections.append(section('Come richiedere un rilievo', f"""
        <p>Per documentare l’avanzamento dei lavori, indica le fasi da confrontare. Per osservare una copertura, specifica le zone che richiedono immagini di dettaglio.</p>
        <ul><li>Indirizzo e area interessata, con una planimetria se disponibile</li>
        <li>Obiettivo delle riprese e punti di osservazione</li>
        <li>Periodo previsto e vincoli di accesso al cantiere</li></ul>
        <p>La fattibilità del volo dipende dalla zona e dalle condizioni operative.</p>
        <a class="button" href="{request}">Prepara la richiesta via email</a>"""))
        return ''.join(sections)
    elif slug == 'energy-management':
        sections.append(section('Quanta energia serve per produrre un pezzo?', """
        <p>Esempio di calcolo per due mesi di produzione omogenea.</p>
        <div class="metrics"><div>Gennaio<h3>2 kWh/pezzo</h3>10.000 kWh per 5.000 pezzi</div>
        <div>Febbraio<h3>1,8 kWh/pezzo</h3>10.800 kWh per 6.000 pezzi</div></div>
        <p>Il consumo totale cresce dell’8%, mentre quello per pezzo scende del 10%. Prima di attribuire il miglioramento a un intervento, verifica i turni, le ore di fermo e il carico delle macchine.</p>"""))
        for heading, items in PAGINE[slug]:
            sections.append(section(heading, cards(items, 'panels')))
    if slug == 'energy-management':
        entries = ''.join(f'<details><summary>{escape(name)}</summary><p>{escape(body)}</p></details>' for name, body in RINNOVABILI)
        sections.append(section('Come cambia il consumo al variare della temperatura?', '''
          <p>In una delle campagne di monitoraggio analizzate, a ogni grado in più di temperatura media esterna corrispondevano circa 3,1 kWh di consumo elettrico giornaliero aggiuntivo.</p>'''
          + temperatura() + '<p>Mettere in relazione consumi, condizioni climatiche e modalità di utilizzo degli impianti permette di comprendere meglio le variazioni della domanda energetica e individuare eventuali inefficienze.</p>'
          + button('caso-residenziale', 'Leggi il caso residenziale')))
        sections.append(section('Energia rinnovabile', f'<div class="faq">{entries}</div>' + pa_button(), 'soft'))
    if slug == 'direzione-dei-lavori':
        sections.append(section('Documentare il cantiere', '<p>Le riprese aeree possono integrare la documentazione delle diverse fasi dei lavori.</p>'
                                + button('rilievi-drone', 'Scopri i rilievi tramite drone'), 'soft'))
    sections.append(cta('Chiedi informazioni sui video' if slug == 'formazione' else 'Parliamo del tuo progetto'))
    return ''.join(sections)


def write_page(slug, title, body):
    description = SERVIZI[slug][1] if slug in SERVIZI else (
        'Analisi dei consumi di edifici e siti produttivi per definire le priorità di intervento e stimare i risparmi.' if slug == 'diagnosi-energetica'
        else 'G&Ing. Consulenza, progettazione ed Energy Management per la transizione energetica.')
    if slug in PROGETTI:
        description = PROGETTI[slug][2]
    elif slug == PA:
        description = 'Diagnosi energetiche, progettazione e incentivi per edifici comunali e scuole.'
    elif slug == 'caso-residenziale':
        description = 'Due campagne di misura in un appartamento per distinguere il consumo di base da un carico ciclico anomalo.'
    elif slug == 'casi-studio':
        description = 'Consumi misurati in un appartamento e risparmio stimato per una centrale di aria compressa in un sito produttivo.'
    doc = f'''<!doctype html>
<html lang="it">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description)}">
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#3d5d60">
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="assets/site.css">
  <script src="assets/mobile-menu.js" defer></script>
</head>
<body>
{header(slug)}
<main id="contenuto">{body}</main>
{footer()}
</body>
</html>
'''
    path = DIST / (f'{slug}.html' if slug else 'index.html')
    path.write_text(doc, encoding='utf-8')


def main():
    DIST.mkdir(exist_ok=True)
    copytree(ROOT / 'assets', DIST / 'assets', dirs_exist_ok=True)
    write_page('', SITE, home())
    pages = {
        PA: ('Ingegneria per la Pubblica Amministrazione', public_sector),
        'chi-siamo': ('Chi siamo', about),
        'sostenibilita': ('Sostenibilità', sustainability),
        'contatti': ('Contatti', contact),
        'diagnosi-energetica': ('Diagnosi energetica', diagnosi),
        'casi-studio': ('Risultati ottenuti', cases),
        'caso-residenziale': ('Consumi elettrici anomali in un appartamento', residential_case),
        'caso-diagnosi-industriale': ('Diagnosi energetica in un sito produttivo', case_detail),
    }
    for slug, project in PROGETTI.items():
        write_page(slug, f'{project[1]} | {SITE}', project_page(slug))
    for slug, (title, render) in pages.items():
        write_page(slug, f'{title} | {SITE}', render())
    for slug, (title, _) in SERVIZI.items():
        write_page(slug, f'{SERVICE_TITLES[slug]} | {SITE}', service(slug))


if __name__ == '__main__':
    main()
