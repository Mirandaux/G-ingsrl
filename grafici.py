"""Grafici anonimi dalla relazione di misura 2026. Solo giornate complete."""

# Novembre: tabella giornaliera pp. 2–3 e schede pp. 21–33.
NOVEMBRE = (23.4, 20.5, 21.9, 43.3, 53.3, 52.0, 47.9, 34.8, 46.9, 39.8, 38.0, 50.1, 52.9)
# Giugno: temperatura media esterna e consumo elettrico, pp. 13 e 15.
GIUGNO = ((25.8, 43.4), (27.4, 43.8), (28.4, 48.1), (29, 52.5),
          (30, 58), (30.5, 56.7), (31.5, 58.6), (30.6, 55.7))


def numero(n):
    return f'{n:.1f}'.replace('.', ',')


def consumi():
    bars = ''.join(
        f'<li><span>{day:02}</span><i style="--v:{value / 60 * 100:.3f}%"></i>'
        f'<b>{numero(value)}</b></li>' for day, value in enumerate(NOVEMBRE, 7))
    return f"""<figure class="energy-chart">
      <figcaption>Consumo elettrico giornaliero <small>Appartamento · 7–19 novembre 2026 · kWh</small></figcaption>
      <ol class="daily-bars" start="7">{bars}</ol>
    </figure>"""


def fasce():
    # Percentuali arrotondate della figura a p. 5.
    return """<figure class="energy-chart">
      <figcaption>Consumi elettrici per fascia oraria <small>Appartamento · 7–19 novembre 2026</small></figcaption>
      <div class="tariffs"><span>F1 <b>38%</b></span><span>F2 <b>24%</b></span><span>F3 <b>38%</b></span></div>
    </figure>"""


def temperatura():
    grid = ''.join(
        f'<path d="M32 {y}H312" stroke="var(--line)"/><text x="6" y="{y+4}">{kwh}</text>'
        for kwh in range(40, 61, 5) for y in [20 + (60-kwh)*8])
    ticks = ''.join(f'<text x="{32+i*40}" y="201" text-anchor="middle">{25+i}</text>'
                    for i in range(8))
    points = ''.join(
        f'<circle cx="{32+(t-25)*40:.1f}" cy="{20+(60-e)*8:.1f}" r="4.5">'
        f'<title>{day} giugno · {numero(t)} °C · {numero(e)} kWh</title></circle>'
        for day, (t, e) in enumerate(GIUGNO, 16))
    rows = ''.join(f'<tr><th scope="row">{day}/06</th><td>{numero(t)}</td><td>{numero(e)}</td></tr>'
                   for day, (t, e) in enumerate(GIUGNO, 16))
    return f"""<figure class="energy-chart climate">
      <figcaption>Consumo elettrico e temperatura esterna
        <small>Appartamento · 16–23 giugno 2026 · kWh al giorno</small></figcaption>
      <svg viewBox="0 0 328 236" aria-hidden="true">
        {grid}{ticks}{points}
        <text x="172" y="228" text-anchor="middle">Temperatura media giornaliera (°C)</text>
      </svg>
      <details><summary>Dati giornalieri</summary>
        <table><thead><tr><th>Data</th><th>Media °C</th><th>kWh</th></tr></thead><tbody>{rows}</tbody></table>
      </details>
    </figure>"""
