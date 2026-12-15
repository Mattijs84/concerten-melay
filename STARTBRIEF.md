# Startbrief: concerten rond Melay

Dit project begint met de kennis uit [Mattijs84/cellosuites](https://github.com/Mattijs84/cellosuites)
(de site "Bach Solo Live", https://mattijs84.github.io/cellosuites/). Lees deze brief eerst; bouw daarna de site.
Verwijder deze brief en de map `sjabloon/` zodra de site en de wekelijkse taak draaien: vanaf dan
zijn de code, de taakinstructie en de git-geschiedenis de bron.

## Doel

Een website met live concerten rond Melay (Haute-Marne, Grand Est, bij Bourbonne-les-Bains), automatisch elke week bijgewerkt,
gepubliceerd via GitHub Pages, op dezelfde manier als Bach Solo Live.

### Keuzes van de eigenaar (15 december 2026)

| Vraag | Keuze |
|---|---|
| Welke concerten? | Klassieke muziek, volksmuziek, koormuziek en religieuze muziek (ook amateurkoren en kerkconcerten, tenzij de eigenaar anders beslist) |
| Gebied | Binnen ± 1 uur rijden van Melay; vermeld per concert de geschatte reistijd |
| Periode | Steeds de komende 3 maanden |
| Taal van de site | Nederlands (programma's mogen in de originele taal blijven) |
| Indeling | Nog open; voorstel: één lijst op datum, te filteren op soort (klassiek / volks / koor / religieus) en plaats |

Gebruik voor elk concert een veld met het soort (een of meer van de vier) en een veld met de reistijd,
bijv. "± 45 min rijden van Melay (schatting)". Neem niets op dat duidelijk verder dan een uur rijden ligt.

## Wat er al klaarstaat

| Pad | Wat | Wat ermee te doen |
|---|---|---|
| `CLAUDE.md`, `.claude/`, `alchemy-workspace.json` | Werkwijze en skills, gelijk aan cellosuites | Zo laten |
| `scripts/render_agenda.js` | Opent agenda's die pas in de browser worden opgebouwd (Chromium via Playwright, voorgeïnstalleerd in de cloudomgeving): scrolt, klikt "meer laden", bladert door genummerde pagina's en print de tekst | Direct bruikbaar: `node scripts/render_agenda.js <url> ...` |
| `scripts/bachtrack_search.py` + regel in `.claude/settings.json` | Vraagt Bachtrack-resultaten op via het eindpunt `json/search/deferred-results`; zoekt nu **per werk** (slug) | Aanpassen aan zoeken op plaats/regio als dat beter past. De toestemmingsregel noemt precies dit pad; houd de bestandsnaam aan of pas de regel mee aan |
| `sjabloon/index.html` | De site van Bach Solo Live met lege datablokken: tabbladen, filters, labels "onbevestigd"/"amateurkoor", data als JSON in `<script type="application/json">` | Ombouwen tot de nieuwe site |
| `sjabloon/check_concerts.py` | Controle van de datablokken (velden, ISO-datums, landen, https-links, sortering, geen concerten in het verleden) | Aanpassen aan het nieuwe dataformaat en naar `scripts/` verplaatsen |
| `sjabloon/pages.yml` | Workflow: draait de controle en publiceert alleen als die slaagt | Paden aanpassen en naar `.github/workflows/` verplaatsen |

De eigenaar moet GitHub Pages aanzetten: repository → Settings → Pages → Source: **GitHub Actions**.

## De wekelijkse taak

Bach Solo Live wordt bijgewerkt door de geplande taak **"Bach Solo Live bijwerken"**
(`trig_01NqgAssbCbtmyAuBhKSjdwA`, maandag 06:43 Europe/Amsterdam, verslag per e-mail).
Lees de actuele instructie met `get_trigger` en gebruik die als basis voor een nieuwe taak voor dit project:
de stappen (clone → lezen → bronnen → WebSearch → regels → JSON vervangen → controles → commit/push → verslag)
en de opbouw van het verslag (nieuwe concerten eerst, "Sites om toe te staan" onderaan) zijn direct herbruikbaar.
Kies een ander tijdstip dan 06:43 op maandag.

Kosten ter vergelijking: een run van Bach Solo Live kost omgerekend $4,50–6,50 aan API-prijzen
(90–120 stappen, 12–18 minuten). Een brede regionale agenda kan meer kosten; begin met een beperkte bronnenlijst.

## Lessen uit Bach Solo Live

Elke les hieronder kostte minstens één foute of gemiste vermelding.

**Bronnen lezen**
- Veel zaalagenda's worden in de browser opgebouwd: curl geeft dan een lege pagina. Volgorde: (1) `sitemap.xml`
  en de losse concertpagina's met JSON-LD (`startDate`, `offers`/`price`, `availability`, `eventStatus`),
  (2) een JSON-API van de site, (3) `scripts/render_agenda.js`.
- JSON-LD-tijden met een `Z` staan in UTC: omrekenen naar Europe/Paris (bijv. `13:00:00Z` = 14:00 in de winter).
- Controleer bij elke datum ook de **weekdag en het jaar**: een festivalpagina kan nog het programma van vorig jaar
  tonen met de nieuwe koptekst (Salon-de-Provence: "samedi 8 août" terwijl 8 augustus 2027 een zondag is).
- Een jubileumdatum is geen concertdatum (11 april 1727, première van de Matthäus-Passion, werd ten onrechte
  een concert op 11 april 2027).
- Agenda-URL's veranderen per seizoen (Opéra de Dijon: `.../calendrier/saison-26-27/...`); neem de link
  vanaf de homepage als de oude 404 geeft.
- Sommige sites blokkeren automatische bezoekers, ook in de browser (Muziekgebouw Amsterdam). Meld die; omzeil ze niet.
- jds.fr: de zoekfunctie gaf via curl soms alleen de homepage terug; concertpagina's zelf zijn wel leesbaar.

**Bevestigen en verwijderen**
- `confirmed: true` alleen als de zaal, het festival, het ensemble of de musicus het concert zelf vermeldt,
  of als twee onafhankelijke bronnen het noemen. Eén aggregator (jds.fr, Bachtrack, Christelijke Concertagenda)
  is geen bevestiging. Kun je de officiële site niet openen, dan ook geen bevestiging op basis van een zoekresultaat.
- Vind je een concert alleen bij een aggregator, zoek het eerst op bij de zaal zelf.
- Verwijder een toekomstig concert alleen met bewijs van de officiële bron (afgelast, of programma zonder het
  gezochte werk). Een aggregator die "afgelast" zegt terwijl de zaal "uitverkocht" toont, wint niet.
- Verzin niets: onbekend blijft `null`.

**Netwerk en toestemming**
- De cloudomgeving **"muziek"** heeft een allowlist met al veel hosts rond Melay. Gebruik die environment
  (of vraag de eigenaar om een eigen). Een host die doorstuurt (bijv. naar `www.`) moet er ook op.
- Hosts die al toegestaan zijn en nuttig voor deze regio: `opera-dijon.fr`, `opera-nancy.fr` / `www.opera-nancy.fr`
  (Opéra national de Lorraine), `www.citemusicale-metz.fr`, `www.lafilature.org` (Mulhouse), `les2scenes.fr`
  (Besançon), `www.bachakademie.de`, `www.basler-madrigalisten.ch`, `www.lacetra.ch`, `goetheanum.ch`,
  `www.goetheanum-buehne.ch`, `srmk.goetheanum.org` (Dornach), `www.ajam.fr` (Alsace), `www.jds.fr`,
  `bachtrack.com`, `festival-salon.fr`, `www.festivalpremiermouvement.com`.
- Bachtrack-resultaten komen via een POST naar `json/search/deferred-results`; de automatische toestemmingscontrole
  weigert die als losse opvraag. Daarom het vaste script met een allow-regel in `.claude/settings.json`.
  Of zo'n regel in een geplande run werkt, werd in Bach Solo Live op 21 december 2026 voor het eerst getest —
  kijk in dat verslag.

**Werkwijze**
- De taak schrijft alleen de datablokken; `check_concerts.py` controleert in de taak én in de workflow.
- Laat elke run nakijken (een herinnering in de sessie op maandag 08:00 werkte goed): diff van de datablokken,
  steekproef tegen de bron, kosten, en de lijst "Sites om toe te staan" (testen of het aan de allowlist of
  aan de site ligt).

## Bronnen om mee te beginnen (regio Melay)

Let op: Bach Solo Live zocht binnen ± 2 uur rijden. Met de grens van ± 1 uur vallen de meeste bronnen
hieronder **buiten** het gebied (Metz, Mulhouse, Bazel en Dornach zeker; Dijon en Nancy waarschijnlijk,
reistijd controleren). Ze zijn vooral nuttig als voorbeeld van hoe zulke agenda's te lezen zijn.

De echte bronnen moet de nieuwe sessie eerst zoeken, in plaatsen binnen ongeveer een uur (schatting, controleren):
Bourbonne-les-Bains, Langres, Chaumont, Vesoul, Jussey, Luxeuil-les-Bains, Plombières-les-Bains,
Vittel/Contrexéville, Neufchâteau, Épinal, Gray. Denk aan: de agenda's van de gemeenten en
toeristenbureaus, parochies en kathedralen (Langres), lokale festivals (zomer), koren en harmonieën,
de departementale agenda's van Haute-Marne, Haute-Saône en Vosges, en jds.fr / Bachtrack voor wat
daar binnen het gebied valt. Voeg elke nieuwe host toe aan de allowlist van "muziek" (de eigenaar keurt dat goed).

| Bron | Plaats | Hoe lezen |
|---|---|---|
| https://opera-dijon.fr/fr/au-programme/calendrier/saison-26-27/musique | Dijon | `render_agenda.js` (3 pagina's) |
| https://www.citemusicale-metz.fr/programmation | Metz | `render_agenda.js` (5 pagina's) |
| https://www.lafilature.org/orchestre-national-de-mulhouse/agenda-osm | Mulhouse | `render_agenda.js` |
| https://opera-nancy.fr | Nancy | curl; agenda-URL nog uitzoeken (de oude `www.opera-national-lorraine.fr/fr/saison` gaf 404) |
| https://www.ajam.fr | Alsace (tournees) | curl |
| https://www.jds.fr | Alsace/Lorraine-agenda (aggregator) | curl, per concertpagina |
| https://www.basler-madrigalisten.ch/termine.html | Bazel | curl |
| https://www.bachakademie.de/de/veranstaltungskalender.html | o.a. Bazel | curl |
| https://goetheanum.ch/de/kalender?viewMode=all | Dornach | curl + detailpagina's |
| https://bachtrack.com | Hele regio | `scripts/bachtrack_search.py` (aanpassen) |
