🇳🇱 [Nederlands](#cure-afvalbeheer-voor-home-assistant) | 🇬🇧 [English](#cure-afvalbeheer-for-home-assistant)

---

# Cure Afvalbeheer voor Home Assistant

Een custom Home Assistant integratie voor Cure Afvalbeheer.

<!-- Tabel zodat de labels en de knoppen in twee nette, uitgelijnde kolommen
     staan die zich op elk scherm aanpassen. -->
<table>
  <tr>
    <td>Integratie toevoegen:</td>
    <td><a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=Sarnog&amp;repository=ha-cure-afvalbeheer&amp;category=integration"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open je Home Assistant-installatie en open deze repository in de Marketplace (of HACS)."></a></td>
  </tr>
  <tr>
    <td>Blueprint:</td>
    <td><a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FSarnog%2Fha-cure-afvalbeheer%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fcure_afvalbeheer%2Fdeviation_warning.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open je Home Assistant-installatie en toon het importvenster voor de blueprint."></a></td>
  </tr>
</table>

De eerste knop opent de repository in de Marketplace (Home Assistant 2026.11
en nieuwer) of in HACS (oudere versies), de tweede importeert de kant-en-klare blueprint — je hoeft geen URL's zelf over
te typen.

## Doel

Deze integratie toont de actuele openingstijden van de milieustraten van een
Cure-gemeente naar keuze (Eindhoven, Valkenswaard of Geldrop-Mierlo).

Daarnaast worden tijdelijke afwijkingen van de reguliere openingstijden verwerkt,
zoals:

- aangepaste openingstijden vanwege het hitteprotocol
- tijdelijke sluitingen (bijvoorbeeld wegens werkzaamheden)
- verbouwingen
- de sluitingsdagen rond feestdagen (Pasen, Koningsdag, Kerstmis, …)
- aangepaste openingstijden op dagen als Kerstavond en Oudejaarsavond —
  later open, eerder dicht, of allebei

Alle informatie wordt rechtstreeks opgehaald vanaf de officiële Cure-website —
er is geen los RSS-abonnement nodig.

## Features

- **Config Flow** — kies een Cure-gemeente (Eindhoven, Valkenswaard of
  Geldrop-Mierlo); voeg dezelfde of een andere gemeente nogmaals toe voor
  meerdere devices.
- **Instelbaar via Opties / Herconfigureren** — het aantal vooruitkijkdagen
  (standaard 5, max. 30) en het update-interval (5-1440 minuten, standaard 60)
  zijn na installatie te wijzigen; via de reconfigure-flow wissel je ook de
  gemeente van een bestaande integratie (met een bevestigingsstap, omdat de
  sensoren en hun geschiedenis dan vervangen worden).
- **Live vanaf de officiële Cure-website** — een DataUpdateCoordinator haalt
  per gemeente de milieustraat-pagina op en parst adressen en openingstijden;
  geen los RSS-abonnement nodig.
- **Automatische locatie-detectie** — milieustraten die Cure aan een
  gemeentepagina toevoegt verschijnen automatisch, zonder herstart. Verdwijnt
  een milieustraat permanent, dan worden de sensoren `unavailable` en biedt
  Home Assistant zelf een verwijderoptie aan.
- **Vijf sensoren per milieustraat** — de status (open/gesloten) met `address`,
  `today` en `upcoming` als attributen, twee "reden"-sensoren (vandaag/morgen)
  en twee timestamp-sensoren ("volgende open" / "volgende gesloten"), zodat je
  al een dag vooraf kunt waarschuwen en de eerstvolgende statuswijziging direct
  bruikbaar is.
- **Tijdelijke afwijkingen** — hitteprotocol, tijdelijke sluitingen en
  verbouwingen worden uit dezelfde pagina geparst en passen de status en
  openingstijden automatisch aan, met een reden erbij. Cure schrijft zo'n
  aankondiging elke keer anders op, dus de integratie leest de gangbare
  schrijfwijzen naast elkaar: "van 13 t/m 15 augustus" net zo goed als "tot
  en met donderdag 16 juli", en "08.00 - 14.00" net zo goed als "08:00 tot
  14:00". Een hitteprotocol geldt alleen op de dagen die het noemt, dus een
  banner die blijft staan nadat de hitte voorbij is verandert niets meer.
- **Feestdagen en sluitingsdagen** — de lijst met sluitingsdagen op de
  gemeentepagina wordt meegenomen, inclusief de dagen met afwijkende
  openingstijden (Kerstavond, Oudejaarsavond). Elke combinatie werkt: alleen
  een andere sluitingstijd, alleen een andere openingstijd, of allebei. De
  kant die Cure niet noemt houdt gewoon de reguliere tijd aan. Cure zet het
  jaartal in het kopje
  ("Sluitingsdagen 2026") en werkt dat niet altijd op tijd bij, dus de
  integratie leest elke datum uit de regels zelf en gebruikt het jaartal in het
  kopje hooguit als hint. Staat een regel in een onbekende schrijfwijze, dan
  wordt die overgeslagen in plaats van verkeerd geïnterpreteerd.
- **Status volgt de klok** — de sensoren rekenen elke minuut opnieuw, dus ze
  springen op de openings- en sluitingstijd zelf om en niet pas bij de
  volgende keer dat de website opgehaald wordt.
- **Robuust bij site-wijzigingen** — bij een plotseling lege parse-uitkomst
  houdt de integratie de laatst bekende goede gegevens aan en toont een
  zichtbare reparatie-melding (**Instellingen → Systeem → Reparaties**), zodat
  je weet dat de data mogelijk verouderd is. Dat geldt zowel voor de
  milieustraten zelf als voor de openingstijden: verdwijnen die uit de
  pagina, dan blijven de laatst bekende tijden staan in plaats van dat alles
  stilzwijgend op "gesloten" springt.
- **Aangekondigde openingstijden** — kondigt Cure nieuwe tijden aan met een
  ingangsdatum ("Vanaf dinsdag 1 december 2026: ..."), dan gelden die vanaf
  die datum in de sensoren, ook in de vooruitblik. Kan een deel van de
  openingstijden niet gelezen worden, of spreekt een aankondiging op de pagina
  de openingstijden tegen, dan verschijnt een reparatie-melding die precies
  noemt wat er niet klopt. Hetzelfde geldt voor mededelingen ("Let op",
  hitteprotocol, sluitingsdagen) en locaties die niet te lezen zijn, ook als
  Cure de indeling van de pagina verandert.
- **Diagnostics** — een downloadbare dump van de config entry en de actuele
  coordinator-data, handig bij bugrapporten.
- **Lokaal merklogo** — geserveerd via de eigen `brand/`-map (Home Assistant
  2026.3+), zonder externe pull request.

Zie [ROADMAP.md](ROADMAP.md) voor toekomstige ideeën en de
[release notes](https://github.com/Sarnog/ha-cure-afvalbeheer/releases) voor de
wijzigingsgeschiedenis per versie.

## Installatie

**Vereist:** Home Assistant **2025.8** of nieuwer. De opties-flow gebruikt
`OptionsFlowWithReload`, dat sinds 2025.8 in Home Assistant zit.

Via de Marketplace (Home Assistant 2026.11 en nieuwer):

1. Ga naar **Instellingen > Marketplace** en kies **Add from link**. Koppel
   GitHub als daarom gevraagd wordt.
2. Voer `https://github.com/Sarnog/ha-cure-afvalbeheer` in en installeer de
   integratie.
3. Herstart Home Assistant.
4. Voeg de integratie toe via Apparaten & Diensten en kies een gemeente.

Via HACS (Home Assistant 2025.8 tot 2026.11):

1. Voeg deze repository toe als Custom Repository.
2. Installeer de integratie.
3. Herstart Home Assistant.
4. Voeg de integratie toe via Apparaten & Diensten en kies een gemeente.

Bestaande HACS-installaties worden bij de update naar 2026.11 automatisch
overgezet naar de Marketplace en blijven updates krijgen.

## Ondersteunde gemeentes

- Eindhoven
- Valkenswaard
- Geldrop-Mierlo

Milieustraat-locaties binnen een gemeente worden automatisch ontdekt uit de
pagina; er is geen aparte configuratie per locatie nodig.

## Gebruik in het dashboard

Elke milieustraat krijgt vijf sensoren:

- **`sensor.<device>_<milieustraat>`** — status `open`/`closed`, met
  `address`, `today` en `upcoming` (de ingestelde vooruitkijkdagen) als
  attributen.
- **`sensor.<device>_<milieustraat>_reden_vandaag`** en
  **`..._reden_morgen`** — leeg (`""`) als er geen afwijking is, anders de
  reden. Welke redenen er zijn, staat in [Redenen](#redenen).
- **`sensor.<device>_<milieustraat>_volgende_open`** en
  **`..._volgende_gesloten`** — timestamp van de eerstvolgende keer dat de
  milieustraat open respectievelijk dicht gaat, binnen het ingestelde
  vooruitkijkvenster (anders `unknown`).

Zoek je eigen entity-ID's op via **Ontwikkelaarshulpmiddelen → Staten** — de
onderstaande voorbeelden gebruiken die van "Milieustraat Acht" in Eindhoven
(`sensor.cure_afvalbeheer_eindhoven_milieustraat_acht`) ter illustratie.

### Voorbeeld: markdown-kaart

Vereist de frontendkaart **[card-mod](https://github.com/thomasloven/lovelace-card-mod)**
(te installeren via de Marketplace of HACS) — HA's markdown-kaart filtert het `style`-attribuut uit HTML (sanitizer), dus
de opmaak (kop centreren, icoon-kleur/animatie) wordt hier via `card_mod`
toegepast in plaats van inline.

Het voorbeeld hieronder gebruikt "Milieustraat Acht" in Eindhoven; pas
**één plek** aan naar je eigen situatie: de entity-ID op de regel
`{%- set sensor = ... -%}` — vervang
`sensor.cure_afvalbeheer_eindhoven_milieustraat_acht` door je eigen sensor
(op te zoeken via Ontwikkelaarshulpmiddelen → Staten). De koptekst wordt
automatisch afgeleid uit de naam van die sensor, dus die hoef je nergens
meer los aan te passen.

```yaml
type: markdown
content: >-
  {#- Bronsensor en attributen ophalen -#}
  {%- set sensor = 'sensor.cure_afvalbeheer_eindhoven_milieustraat_acht' -%}
  {%- set vandaag = state_attr(sensor, 'today') -%}
  {%- set upcoming = state_attr(sensor, 'upcoming') or [] -%}
  {%- set adres = state_attr(sensor, 'address') -%}
  {#- Naam en hulpsensoren worden afgeleid van de bronsensor hierboven -#}
  {%- set volledig = state_attr(sensor, 'friendly_name') or '' -%}
  {#- Alles vóór het woord 'Milieustraat' weglaten (integratie- en apparaatnaam)
  -#}
  {%- set pos = (volledig | lower).find('milieustraat') -%}
  {%- set naam = volledig[pos:] if pos >= 0 else (volledig or 'Milieustraat')
  -%}
  {%- set s_open = states(sensor ~ '_volgende_open') -%}
  {%- set s_dicht = states(sensor ~ '_volgende_gesloten') -%}
  {#- Is de milieustraat op dit moment daadwerkelijk open? -#}
  {%- set nu_open = vandaag is not none and not vandaag.closed
        and vandaag.opens is not none and vandaag.closes is not none
        and now() >= today_at(vandaag.opens) and now() < today_at(vandaag.closes) -%}
  {#- Sluitingstijd voorbij? Dan geldt vandaag als gesloten -#}
  {%- set na_sluiting = vandaag is not none and not vandaag.closed and
  vandaag.closes is not none and now() >= today_at(vandaag.closes) -%}
  {#- Alleen de sensor die nu telt hoeft een geldig tijdstip te hebben; zo niet:
  regel weglaten -#}
  {%- set d_open = as_datetime(s_open, none) -%}
  {%- set d_dicht = as_datetime(s_dicht, none) -%}
  {%- set toon_teller = (d_dicht if nu_open else d_open) is not none -%}
  {#- Datum van yyyy-mm-dd naar dd-mm-yyyy -#}
  {%- macro datum_nl(d) -%}
  {%- set s = d | string -%}{{ s[8:10] }}-{{ s[5:7] }}-{{ s[0:4] }}
  {%- endmacro -%}
  {#- Aftellen naar een timestamp-sensor: de frontend doet dit alleen in
  entity-rijen, hier zelf rekenen -#}
  {%- macro aftellen(t) -%}
  {%- set d = as_datetime(t, none) -%}
  {%- if d is none -%}onbekend
  {%- else -%}
  {%- set sec = ((d - now()).total_seconds() | int, 0) | max -%}
  {%- set dg = (sec // 86400) | int -%}
  {%- set uu = ((sec % 86400) // 3600) | int -%}
  {%- set mm = ((sec % 3600) // 60) | int -%}
  {%- if dg > 0 -%}{{ dg }} {{ 'dag' if dg == 1 else 'dagen' }}{% if uu > 0 %}
  en {{ uu }} uur{% endif %}
  {%- elif uu > 0 -%}{{ uu }} uur{% if mm > 0 %} en {{ mm }} min{% endif %}
  {%- elif mm > 0 -%}{{ mm }} min
  {%- else -%}minder dan een minuut
  {%- endif -%}
  {%- endif -%}
  {%- endmacro -%}
  <h2>{{ naam }}</h2>


  **Vandaag:** {% if vandaag is none %}Onbekend{% elif vandaag.closed or
  na_sluiting %}Gesloten{% else %}Geopend van {{ vandaag.opens }} tot {{
  vandaag.closes }}{% endif %}

  {% if toon_teller %}
  {% if nu_open %}**Sluit over:** {{ aftellen(s_dicht) }}{%
  else %}**Weer open over:** {{ aftellen(s_open) }}{% endif %}

  {% endif %}
  {% if adres %}

  [🧭 Route naar {{ naam
  }}](https://www.google.com/maps/dir/?api=1&destination={{ adres | urlencode
  }})

  {% endif %}
  **Openingstijden de komende dagen:**
  {% for dag in upcoming %}

  - {% if dag.reason %}<ha-icon icon="mdi:alert-outline"></ha-icon>{% endif %}{{
  datum_nl(dag.date) }}: {% if dag.closed %}Gesloten{% else %}Open van {{
  dag.opens }} tot {{ dag.closes }}{% endif %}{% if dag.reason %} — {{
  dag.reason }}{% endif %}

  {%- endfor %}
card_mod:
  style:
    ha-markdown $: >
      /* Kop centreren (style-attribuut werkt niet, sanitizer stript het) */

      ha-markdown-element h2 {
        text-align: center;
      }

      /* Bullets en de standaard lijst-inspring weg: het icoon neemt die plek in
      */

      ha-markdown-element ul {
        list-style: none;
        padding-inline-start: 0 !important;   /* browser zet hier standaard 40px */
        margin-inline-start: 0 !important;
        margin: 0;
      }

      /* Alle tekstregels dezelfde smalle inspring: precies genoeg voor het
      icoon */

      ha-markdown-element p,

      ha-markdown-element li {
        padding-left: 26px;   /* 20px icoon + 6px lucht */
      }

      /* Icoon absoluut in die ruimte, dus buiten de tekstflow: geen inspringing
      */

      ha-markdown-element li {
        position: relative;
      }

      ha-markdown-element li ha-icon {
        position: absolute;
        left: 0;
        top: 1px;              /* fijnafstelling verticaal */
      }

      /* Waarschuwingsicoon: donkeroranje + knipperen */

      ha-markdown-element ha-icon {
        color: darkorange;
        --mdc-icon-size: 20px;
        vertical-align: text-bottom;   /* icoon netjes op de tekstregel */
        animation: knipper-alert 1.5s ease-in-out infinite;
      }

      @keyframes knipper-alert {
        50% { opacity: 0.25; }
      }
```

De koptekst wordt automatisch afgeleid uit de `friendly_name` van de
bronsensor (alles vanaf het woord "Milieustraat"), en staat gecentreerd via
`card_mod`. "Vandaag" toont "Gesloten" zodra de sluitingstijd is
gepasseerd, ook al staat er geen afwijking actief (de `na_sluiting`-check
vergelijkt het huidige tijdstip met `vandaag.closes`). Zodra de "volgende
open"- en "volgende gesloten"-sensoren een geldige waarde binnen het
vooruitkijkvenster hebben, toont de kaart daaronder ook een aftelling:
"Sluit over: ..." als de milieustraat nu open is, of "Weer open over: ..."
als die nu gesloten is (in dagen/uren/minuten, via de `aftellen`-macro);
zonder geldige waarde blijft die regel gewoon weg. Is het `address`-attribuut
van de sensor bekend, dan verschijnt daaronder een klikbare
**🧭 Route naar ...**-link: tikken opent op een mobiel de navigatie-app met
de route naar de milieustraat (een `maps/dir`-link met het URL-gecodeerde
adres). Zonder adres blijft die regel weg. Datums worden via de
`datum_nl`-macro in `dd-mm-jjjj`-notatie getoond. Elke dag in de lijst
krijgt nu een eigen, knipperend waarschuwingsicoon (`mdi:alert-outline`)
zodra die specifieke dag een `reason` heeft, in plaats van één icoon bij
een kop die af en toe wisselt — de bijbehorende CSS zorgt ervoor dat het
icoon los van de tekst staat, zodat regels zonder afwijking niet
inspringen.

**Werkt dit automatisch mee met het ingestelde aantal vooruitkijkdagen?** Ja.
Het aantal dagen dat de integratie toont is instelbaar via **Instellingen →
Apparaten & Diensten → Cure Afvalbeheer → Configureren**: standaard 5, met
een maximum van 30. De `{% for dag in upcoming %}`-lus in de kaart telt
nergens hard tot 5 — hij loopt over precies wat de sensor aanlevert. Stel je
10 dagen vooruitkijken in, dan toont de kaart 10 regels; bij 30 dagen worden
dat er 30. Er hoeft dus niets aan de kaart zelf te veranderen.

Twee dingen om in gedachten te houden naarmate je richting het maximum gaat:

- **Hoogte/scroll**: plaats je deze kaart in een layout met een vaste hoogte
  (bijvoorbeeld naast andere kaarten in een kolom), dan kan een lange lijst
  een scrollbalk krijgen. Zet in dat geval `overflow: visible` en/of
  `height: auto` op de omliggende container.
- **Leesbaarheid**: bij 30 dagen wordt de kaart behoorlijk lang. Wil je dan
  liever alleen de dagen mét een afwijking zien in plaats van alle dagen,
  filter `upcoming` dan op `dag.reason` (zoals in een eerdere versie van dit
  voorbeeld) zodra de lijst lang wordt — dat is een keuze, geen noodzaak.

### Waarschuwing bij een afwijking morgen

Hiervoor bestaat de aparte "reden morgen"-sensor: de melding komt binnen
zodra Cure de wijziging aankondigt, niet pas op de dag zelf. Er zijn twee
manieren, van simpel naar flexibel:

1. **Kant-en-klare blueprint.** Klik de **Blueprint**-badge bovenaan dit
   bestand om
   [`deviation_warning.yaml`](blueprints/automation/cure_afvalbeheer/deviation_warning.yaml)
   te importeren, en kies daarna in een keuzemenu de milieustraat (de
   bijbehorende "... reden morgen"-sensor) en je telefoon (een toestel dat
   de HA Companion App draait). Titel en tekst worden automatisch ingevuld,
   geen sjablonen typen nodig; optioneel bewaak je meerdere milieustraten
   tegelijk en kies je op Android een eigen meldingskanaal. Home Assistant
   vraagt bij het opslaan zelf om een naam voor de automation.
2. **Zelf een automation bouwen**, voor volledige controle. Laat een
   **status**-trigger reageren op de `..._reden_morgen`-sensor van je
   milieustraat en filter met een template-conditie op de overgang van
   "geen afwijking" (`''`) naar een reden — bijvoorbeeld
   `{{ trigger.from_state.state == '' and trigger.to_state.state != '' }}` —
   en stuur in de actie een melding met `{{ trigger.to_state.state }}` als
   reden. De sensorwaarde is leeg (`""`) zolang er geen afwijking is, en
   anders een van de redenen uit [Redenen](#redenen).

### Redenen

De reden-sensoren geven aan *waarom* een dag afwijkt van het reguliere
rooster. Cure noemt de aanleiding in gewone zinnen, dus de integratie leidt
er een van deze waarden uit af:

| Reden | Wanneer |
| --- | --- |
| `hitteprotocol` | Aangepaste tijden vanwege de hitte. |
| `weersomstandigheden` | Vorst, gladheid, ijzel, sneeuw, storm of noodweer. |
| `verbouwing` | Een milieustraat die verbouwd wordt. |
| `werkzaamheden` | Werkzaamheden, onderhoud of wegwerkzaamheden. |
| `storing` | Een storing of stroomuitval. |
| `sluitingsdag` | Een dag uit de sluitingsdagenlijst (feestdagen). |
| `aangepaste openingstijden` | Andere tijden, zonder herkenbare aanleiding. |
| `sluiting` | Dicht, zonder herkenbare aanleiding. |

Een melding die aangepaste tijden aankondigt houdt de milieustraat open: de
reden-sensor vertelt dan waarom de tijden anders zijn, terwijl de
status-sensor gewoon `open` blijft binnen die tijden. Alleen een melding die
zegt dat de milieustraat *gesloten* of *dicht* is, sluit de dag helemaal.

### Voorbeeld: navigatie-knop

Gebruikt het `address`-attribuut om op een mobiele telefoon rechtstreeks
naar de gekozen (of standaard) navigatie-app te linken, met de route naar
de milieustraat. Pas **één plek** aan: de entity-ID op de regel
`{%- set sensor = ... -%}`.

```yaml
type: markdown
content: |
  {%- set sensor = 'sensor.cure_afvalbeheer_eindhoven_milieustraat_acht' -%}
  {%- set adres = state_attr(sensor, 'address') -%}
  [🧭 Route naar Milieustraat Acht](https://www.google.com/maps/dir/?api=1&destination={{ adres | urlencode }})
```

Tikken op de link opent op een mobiele telefoon het OS-brede keuzemenu
voor navigatie-apps (of direct de ingestelde standaard-app), met de route
vanaf de huidige locatie van de gebruiker — dat gedrag regelt het
besturingssysteem zelf bij een `maps/dir`-link, niet de integratie. Er is
geen extra frontendkaart voor nodig: de link staat gewoon in dezelfde
markdown-kaart als de andere voorbeelden, zodat de Jinja-templating
gegarandeerd werkt (in tegenstelling tot een `tap_action: url` met een
getemplatete URL, wat standaard Lovelace-kaarten niet betrouwbaar
ondersteunen).

## Architectuur

Zie [ARCHITECTURE.md](ARCHITECTURE.md).

## Ontwikkeling

Gebruik:

- Python 3.13
- Ruff
- pytest
- mutmut (mutatietests op `parsing/`: `mutmut run`, daarna `mutmut results`)
- Home Assistant development guidelines

## Licentie

MIT

## Steun dit project ☕

Vind je deze integratie nuttig? Een kleine bijdrage houdt de koffie warm
en de commits komend. Volledig vrijblijvend natuurlijk!

<!-- Ko-fi badge via shields.io, geen externe tracking -->
[![Koop me een koffie op Ko-fi](https://img.shields.io/badge/Ko--fi-Koop%20me%20een%20koffie-FF5E5B?style=for-the-badge&logo=kofi&logoColor=white)](https://ko-fi.com/sarnog)

<!-- GitHub Sponsors badge, toont live het aantal sponsors -->
[![Sponsor via GitHub](https://img.shields.io/github/sponsors/sarnog?style=for-the-badge&logo=github&label=Sponsors&color=EA4AAA)](https://github.com/sponsors/sarnog)

---

# Cure Afvalbeheer for Home Assistant

A custom Home Assistant integration for Cure Afvalbeheer.

<!-- Table so the labels and the buttons sit in two neat, aligned columns
     that adapt to any screen size. -->
<table>
  <tr>
    <td>Add integration:</td>
    <td><a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=Sarnog&amp;repository=ha-cure-afvalbeheer&amp;category=integration"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Open your Home Assistant instance and open this repository in the Marketplace (or HACS)."></a></td>
  </tr>
  <tr>
    <td>Blueprint:</td>
    <td><a href="https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FSarnog%2Fha-cure-afvalbeheer%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fcure_afvalbeheer%2Fdeviation_warning.yaml"><img src="https://my.home-assistant.io/badges/blueprint_import.svg" alt="Open your Home Assistant instance and show the blueprint import dialog."></a></td>
  </tr>
</table>

The first button opens the repository in the Marketplace (Home Assistant
2026.11 and newer) or in HACS (older versions), the second imports the ready-made blueprint - no need to type any URLs in
yourself.

## Purpose

This integration shows the current opening hours of the recycling centres
(milieustraten) for a Cure municipality of your choice (Eindhoven,
Valkenswaard, or Geldrop-Mierlo).

It also processes temporary deviations from the regular opening hours, such
as:

- adjusted opening hours due to the heat protocol
- temporary closures (e.g. due to maintenance work)
- renovations
- the closing days around public holidays (Easter, King's Day, Christmas, …)
- adjusted hours on days such as Christmas Eve and New Year's Eve — opening
  later, closing earlier, or both

All information is fetched directly from the official Cure website — no
separate RSS subscription is needed.

## Features

- **Config Flow** — pick a Cure municipality (Eindhoven, Valkenswaard or
  Geldrop-Mierlo); add the same or a different municipality again for multiple
  devices.
- **Configurable via Options / Reconfigure** — the number of forecast days
  (default 5, max 30) and the update interval (5-1440 minutes, default 60) can
  be changed after installation; the reconfigure flow also lets you switch an
  existing integration's municipality (with a confirmation step, since the
  sensors and their history are then replaced).
- **Live from the official Cure website** — a DataUpdateCoordinator fetches
  each municipality's recycling-centre page and parses addresses and opening
  hours; no separate RSS subscription needed.
- **Automatic location discovery** — recycling centres that Cure adds to a
  municipality page appear automatically, without a restart. If one permanently
  disappears, its sensors become `unavailable` and Home Assistant offers a
  removal option.
- **Five sensors per recycling centre** — the status (open/closed) with
  `address`, `today` and `upcoming` attributes, two "reason" sensors
  (today/tomorrow) and two timestamp sensors ("next open" / "next close"), so
  you can warn a day ahead and the next status change is directly usable.
- **Temporary deviations** — heat protocol, temporary closures and renovations
  are parsed from the same page and automatically adjust the status and opening
  hours, with a reason attached. Cure words such an announcement differently
  every time, so the integration reads the spellings in common use side by
  side: "van 13 t/m 15 augustus" as readily as "tot en met donderdag 16 juli",
  and "08.00 - 14.00" as readily as "08:00 tot 14:00". A heat protocol applies
  only on the days it names, so a banner left standing once the heat has passed
  changes nothing.
- **Public holidays and closing days** — the list of closing days on the
  municipality page is picked up as well, including the days with adjusted
  hours (Christmas Eve, New Year's Eve). Every combination works: a different
  closing time only, a different opening time only, or both. Whichever side
  Cure leaves unmentioned simply keeps its regular time. Cure puts the year in
  the
  heading ("Sluitingsdagen 2026") and does not always update it in time, so the
  integration reads every date from the entries themselves and treats the year
  in the heading as no more than a hint. An entry in an unfamiliar wording is
  skipped rather than misread.
- **Status follows the clock** — the sensors recompute every minute, so they
  flip at the opening and closing time itself rather than at the next time the
  website is fetched.
- **Robust against site changes** — on a suddenly empty parse result the
  integration keeps the last known good data and shows a visible repair
  notification (**Settings → System → Repairs**), so you know the data may be
  stale. This covers both the recycling centres themselves and the opening
  hours: should those disappear from the page, the last known times stay in
  place instead of everything silently flipping to "closed".
- **Announced opening hours** — when Cure announces new hours with a start
  date ("Vanaf dinsdag 1 december 2026: ..."), the sensors use them from that
  date on, forecast included. If part of the opening hours cannot be read, or
  an announcement on the page contradicts them, a repair notification lists
  exactly what does not add up. The same goes for notices ("Let op", heat
  protocol, closing days) and locations that cannot be read, also when Cure
  changes the page layout.
- **Diagnostics** — a downloadable dump of the config entry and the current
  coordinator data, handy for bug reports.
- **Local brand logo** — served via the integration's own `brand/` folder
  (Home Assistant 2026.3+), with no external pull request.

See [ROADMAP.md](ROADMAP.md) for future ideas and the
[release notes](https://github.com/Sarnog/ha-cure-afvalbeheer/releases) for the
per-version change history.

## Installation

**Requires:** Home Assistant **2025.8** or newer. The options flow uses
`OptionsFlowWithReload`, which Home Assistant has shipped since 2025.8.

Via the Marketplace (Home Assistant 2026.11 and newer):

1. Go to **Settings > Marketplace** and choose **Add from link**. Connect
   GitHub when asked.
2. Enter `https://github.com/Sarnog/ha-cure-afvalbeheer` and install the
   integration.
3. Restart Home Assistant.
4. Add the integration via Devices & Services and pick a municipality.

Via HACS (Home Assistant 2025.8 up to 2026.11):

1. Add this repository as a Custom Repository.
2. Install the integration.
3. Restart Home Assistant.
4. Add the integration via Devices & Services and pick a municipality.

Existing HACS installs are moved to the Marketplace automatically when
updating to 2026.11 and keep receiving updates.

## Supported municipalities

- Eindhoven
- Valkenswaard
- Geldrop-Mierlo

Recycling centre locations within a municipality are discovered
automatically from the page; no separate per-location configuration is
needed.

## Using it on your dashboard

Each recycling centre gets five sensors:

- **`sensor.<device>_<milieustraat>`** — status `open`/`closed`, with
  `address`, `today` and `upcoming` (the configured forecast days) as
  attributes.
- **`sensor.<device>_<milieustraat>_reden_vandaag`** and
  **`..._reden_morgen`** — empty (`""`) if there is no deviation, otherwise
  the reason. See [Reasons](#reasons) for the full list. These values are
  always Dutch, since that is what the integration itself produces.
- **`sensor.<device>_<milieustraat>_volgende_open`** and
  **`..._volgende_gesloten`** — timestamp of the next time the recycling
  centre opens and closes respectively, within the configured forecast
  window (otherwise `unknown`).

Look up your own entity IDs via **Developer Tools → States** — the examples
below use those of "Milieustraat Acht" in Eindhoven
(`sensor.cure_afvalbeheer_eindhoven_milieustraat_acht`) for illustration.

### Example: markdown card

Requires the frontend card
**[card-mod](https://github.com/thomasloven/lovelace-card-mod)** (install it
via the Marketplace or HACS) — HA's
markdown card strips the `style` attribute from HTML (sanitizer), so the
styling (centered heading, icon colour/animation) is applied here via
`card_mod` instead of inline.

The example below uses "Milieustraat Acht" in Eindhoven; adjust **one
spot** for your own situation: the entity ID on the
`{%- set sensor = ... -%}` line — replace
`sensor.cure_afvalbeheer_eindhoven_milieustraat_acht` with your own sensor
(look it up via Developer Tools → States). The heading is derived
automatically from that sensor's name, so there is nothing else to change
by hand.

```yaml
type: markdown
content: >-
  {#- Fetch the source sensor and its attributes -#}
  {%- set sensor = 'sensor.cure_afvalbeheer_eindhoven_milieustraat_acht' -%}
  {%- set today = state_attr(sensor, 'today') -%}
  {%- set upcoming = state_attr(sensor, 'upcoming') or [] -%}
  {%- set address = state_attr(sensor, 'address') -%}
  {#- The name and helper sensors are derived from the source sensor above -#}
  {%- set full_name = state_attr(sensor, 'friendly_name') or '' -%}
  {#- Drop everything before the word 'Milieustraat' (integration and device
  name) -#}
  {%- set pos = (full_name | lower).find('milieustraat') -%}
  {%- set name = full_name[pos:] if pos >= 0 else (full_name or 'Milieustraat')
  -%}
  {%- set s_open = states(sensor ~ '_volgende_open') -%}
  {%- set s_close = states(sensor ~ '_volgende_gesloten') -%}
  {#- Is the recycling centre actually open right now? -#}
  {%- set now_open = today is not none and not today.closed
        and today.opens is not none and today.closes is not none
        and now() >= today_at(today.opens) and now() < today_at(today.closes) -%}
  {#- Past closing time? Then today counts as closed -#}
  {%- set past_closing = today is not none and not today.closed and
  today.closes is not none and now() >= today_at(today.closes) -%}
  {#- Only the sensor that currently matters needs a valid timestamp; skip the
  line if not -#}
  {%- set d_open = as_datetime(s_open, none) -%}
  {%- set d_close = as_datetime(s_close, none) -%}
  {%- set show_countdown = (d_close if now_open else d_open) is not none -%}
  {#- Date from yyyy-mm-dd to dd-mm-yyyy -#}
  {%- macro format_date(d) -%}
  {%- set s = d | string -%}{{ s[8:10] }}-{{ s[5:7] }}-{{ s[0:4] }}
  {%- endmacro -%}
  {#- Counting down to a timestamp sensor: the frontend only does this in
  entity rows, so it's calculated here -#}
  {%- macro countdown(t) -%}
  {%- set d = as_datetime(t, none) -%}
  {%- if d is none -%}unknown
  {%- else -%}
  {%- set sec = ((d - now()).total_seconds() | int, 0) | max -%}
  {%- set days = (sec // 86400) | int -%}
  {%- set hours = ((sec % 86400) // 3600) | int -%}
  {%- set mins = ((sec % 3600) // 60) | int -%}
  {%- if days > 0 -%}{{ days }} {{ 'day' if days == 1 else 'days' }}{% if hours > 0 %}
  and {{ hours }} hour{% if hours != 1 %}s{% endif %}{% endif %}
  {%- elif hours > 0 -%}{{ hours }} hour{% if hours != 1 %}s{% endif %}{% if mins > 0 %} and {{ mins }} min{% endif %}
  {%- elif mins > 0 -%}{{ mins }} min
  {%- else -%}less than a minute
  {%- endif -%}
  {%- endif -%}
  {%- endmacro -%}
  <h2>{{ name }}</h2>


  **Today:** {% if today is none %}Unknown{% elif today.closed or
  past_closing %}Closed{% else %}Open from {{ today.opens }} to {{
  today.closes }}{% endif %}

  {% if show_countdown %}
  {% if now_open %}**Closes in:** {{ countdown(s_close) }}{%
  else %}**Opens again in:** {{ countdown(s_open) }}{% endif %}

  {% endif %}
  {% if address %}

  [🧭 Route to {{ name
  }}](https://www.google.com/maps/dir/?api=1&destination={{ address | urlencode
  }})

  {% endif %}
  **Opening hours for the coming days:**
  {% for day in upcoming %}

  - {% if day.reason %}<ha-icon icon="mdi:alert-outline"></ha-icon>{% endif %}{{
  format_date(day.date) }}: {% if day.closed %}Closed{% else %}Open from {{
  day.opens }} to {{ day.closes }}{% endif %}{% if day.reason %} — {{
  day.reason }}{% endif %}

  {%- endfor %}
card_mod:
  style:
    ha-markdown $: >
      /* Center the heading (style attribute doesn't work, sanitizer strips it) */

      ha-markdown-element h2 {
        text-align: center;
      }

      /* Remove bullets and the default list indent: the icon takes that space */

      ha-markdown-element ul {
        list-style: none;
        padding-inline-start: 0 !important;   /* browsers default this to 40px */
        margin-inline-start: 0 !important;
        margin: 0;
      }

      /* Same narrow indent for every line: just enough room for the icon */

      ha-markdown-element p,

      ha-markdown-element li {
        padding-left: 26px;   /* 20px icon + 6px spacing */
      }

      /* Position the icon absolutely in that space, outside the text flow */

      ha-markdown-element li {
        position: relative;
      }

      ha-markdown-element li ha-icon {
        position: absolute;
        left: 0;
        top: 1px;              /* fine-tune vertical alignment */
      }

      /* Warning icon: dark orange + blinking */

      ha-markdown-element ha-icon {
        color: darkorange;
        --mdc-icon-size: 20px;
        vertical-align: text-bottom;   /* keep the icon on the text line */
        animation: blink-alert 1.5s ease-in-out infinite;
      }

      @keyframes blink-alert {
        50% { opacity: 0.25; }
      }
```

The heading is derived automatically from the source sensor's
`friendly_name` (everything from the word "Milieustraat" onward), and is
centered via `card_mod`. "Today" shows "Closed" once the closing time has
passed, even when no deviation is active (the `past_closing` check
compares the current time against `today.closes`). Once the "next open"
and "next close" sensors have a valid value within the forecast window,
the card also shows a countdown below that: "Closes in: ..." if the
recycling centre is currently open, or "Opens again in: ..." if it is
currently closed (in days/hours/minutes, via the `countdown` macro);
without a valid value, that line is simply omitted. If the sensor's
`address` attribute is known, a clickable **🧭 Route to ...** link appears
below that: tapping it opens the navigation app on a phone with the route to
the recycling centre (a `maps/dir` link with the URL-encoded address).
Without an address, that line is omitted. Dates are shown in
`dd-mm-yyyy` notation via the `format_date` macro. Every day in the list
now gets its own blinking warning icon (`mdi:alert-outline`) whenever that
specific day has a `reason`, instead of a single icon next to a heading
that occasionally switches — the accompanying CSS keeps the icon separate
from the text so lines without a deviation do not get indented.

**Does this automatically follow the configured number of forecast days?**
Yes. The number of days the integration shows is configurable via
**Settings → Devices & Services → Cure Afvalbeheer → Configure**: default
5, with a maximum of 30. The `{% for day in upcoming %}` loop in the card
never hardcodes a count of 5 — it simply loops over whatever the sensor
provides. Set the integration to look 10 days ahead and the card shows 10
lines; at 30 days it shows 30. Nothing in the card itself needs to change.

Two things to keep in mind as you get closer to the maximum:

- **Height/scrolling**: if you place this card in a layout with a fixed
  height (e.g. next to other cards in a column), a long list can end up
  with a scrollbar. In that case, set `overflow: visible` and/or
  `height: auto` on the surrounding container.
- **Readability**: at 30 days the card gets quite long. If you would rather
  only see the days with a deviation instead of every day, filter
  `upcoming` on `day.reason` (as in an earlier version of this example)
  once the list gets long — that is a choice, not a requirement.

### Warning about a deviation tomorrow

This is exactly why a dedicated "reason tomorrow" sensor exists: the
notification comes in as soon as Cure announces the change, not only once
the day itself arrives. There are two ways, from simple to flexible:

1. **Ready-made blueprint.** Click the **Blueprint** badge at the top of
   this file to import
   [`deviation_warning.yaml`](blueprints/automation/cure_afvalbeheer/deviation_warning.yaml),
   then pick the recycling centre (its matching "... reden morgen" sensor)
   and your phone (a device running the HA Companion App) from a menu. The
   title and text are filled in automatically, no templates to write
   yourself; you can optionally watch several recycling centres at once and,
   on Android, choose a dedicated notification channel. Home Assistant
   prompts you for a name when saving.
2. **Build your own automation**, for full control. Use a **state** trigger
   on your recycling centre's `..._reden_morgen` sensor and filter with a
   template condition for the transition from "no deviation" (`''`) to a
   reason — for example
   `{{ trigger.from_state.state == '' and trigger.to_state.state != '' }}` —
   then send a notification with `{{ trigger.to_state.state }}` as the
   reason. The sensor value is empty (`""`) while there is no deviation, and
   otherwise one of the reasons listed under [Reasons](#reasons).

### Reasons

The reason sensors say *why* a day deviates from the regular schedule. Cure
names the cause in ordinary sentences, so the integration derives one of
these values from it:

| Reason | When |
| --- | --- |
| `hitteprotocol` | Adjusted hours because of the heat. |
| `weersomstandigheden` | Frost, black ice, snow, storm or severe weather. |
| `verbouwing` | A recycling centre being rebuilt. |
| `werkzaamheden` | Works, maintenance or roadworks. |
| `storing` | A fault or power failure. |
| `sluitingsdag` | A day from the closing days list (public holidays). |
| `aangepaste openingstijden` | Different hours, with no recognisable cause. |
| `sluiting` | Shut, with no recognisable cause. |

A notice announcing adjusted hours keeps the location open: the reason
sensor then tells you why the hours differ, while the status sensor stays
`open` within those hours. Only a notice saying the location is *gesloten*
or *dicht* closes the day entirely.

### Example: navigation button

Uses the `address` attribute to link straight to a navigation app on a
mobile phone, with the route to the recycling centre. Adjust **one
spot**: the entity ID on the `{%- set sensor = ... -%}` line.

```yaml
type: markdown
content: |
  {%- set sensor = 'sensor.cure_afvalbeheer_eindhoven_milieustraat_acht' -%}
  {%- set address = state_attr(sensor, 'address') -%}
  [🧭 Route to Milieustraat Acht](https://www.google.com/maps/dir/?api=1&destination={{ address | urlencode }})
```

Tapping the link on a mobile phone opens the OS-wide navigation app
chooser (or the configured default app directly), with the route from the
user's current location - the operating system handles that behaviour for
a `maps/dir` link, not the integration. No extra frontend card is needed: the
link just lives in the same markdown card style as the other examples, so
the Jinja templating is guaranteed to work (unlike a `tap_action: url`
with a templated URL, which standard Lovelace cards don't reliably
support).

## Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md).

## Development

Uses:

- Python 3.13
- Ruff
- pytest
- mutmut (mutation tests on `parsing/`: `mutmut run`, then `mutmut results`)
- Home Assistant development guidelines

## License

MIT

## Support this project ☕

Do you find this integration useful? A small contribution keeps the coffee
warm and the commits coming. Entirely optional, of course!

<!-- Ko-fi badge via shields.io, no external tracking -->
[![Buy me a coffee on Ko-fi](https://img.shields.io/badge/Ko--fi-Buy%20me%20a%20coffee-FF5E5B?style=for-the-badge&logo=kofi&logoColor=white)](https://ko-fi.com/sarnog)

<!-- GitHub Sponsors badge, shows the sponsor count live -->
[![Sponsor via GitHub](https://img.shields.io/github/sponsors/sarnog?style=for-the-badge&logo=github&label=Sponsors&color=EA4AAA)](https://github.com/sponsors/sarnog)
