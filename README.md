# G&Ing · Green Engineering

Sito istituzionale statico generato con Python 3 e senza dipendenze esterne.

```sh
python3 build.py
python3 -m http.server 3000 --bind 0.0.0.0 --directory dist
```

Apri la homepage sulla porta 3000. Per la pubblicazione statica, usa il contenuto di `dist/`. I contenuti condivisi e le schede dei servizi sono in `contenuti.py`. Le pagine e i componenti comuni sono in `build.py`.

La fotografia della homepage è illustrativa e generata per sostituire l’immagine con filigrana del mockup. Il caso industriale riassume il metodo in forma anonima. Prima della pubblicazione verificare i testi tecnici, le biografie, i dati societari e i contenuti legali. La scheda drone attende il materiale dedicato e la pagina Formazione attende l’URL ufficiale del canale YouTube.
