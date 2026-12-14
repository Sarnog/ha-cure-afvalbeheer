🇳🇱 [Nederlands](#merklogo) | 🇬🇧 [English](#brand-logo)

---

# Merklogo

Sinds **Home Assistant 2026.3** kan een custom integratie zijn eigen merklogo
gewoon meeleveren in de integratie zelf — een externe pull request naar
[home-assistant/brands](https://github.com/home-assistant/brands) is niet
meer nodig. Home Assistant leest de afbeeldingen automatisch uit een
`brand/`-map binnen de integratie (`custom_components/cure_afvalbeheer/brand/`)
en geeft die voorrang boven de centrale brands-CDN. Er is geen aanpassing in
`manifest.json` voor nodig. De integratie zelf werkt al vanaf Home Assistant
2025.8 (`hacs.json`: `"homeassistant": "2025.8.0"`); op versies vóór 2026.3
wordt het meegeleverde logo alleen niet getoond, verder werkt alles gewoon.

De daadwerkelijke, actieve bestanden staan dus in
`custom_components/cure_afvalbeheer/brand/`:

- `icon.png` (256×256)
- `icon@2x.png` (512×512)
- `logo.png` (256×256)
- `logo@2x.png` (512×512)

`logo-source.svg` in deze map is alleen het originele bronbestand (het
officiële Cure-logo), bewaard voor als de PNG's ooit opnieuw gegenereerd
moeten worden — dit bestand wordt door Home Assistant zelf niet gebruikt.

---

# Brand logo

Since **Home Assistant 2026.3**, a custom integration can simply bundle its
own brand logo inside the integration itself — an external pull request to
[home-assistant/brands](https://github.com/home-assistant/brands) is no
longer needed. Home Assistant automatically reads the images from a
`brand/` folder inside the integration
(`custom_components/cure_afvalbeheer/brand/`) and gives it priority over the
central brands CDN. No change to `manifest.json` is needed. The integration itself works from Home Assistant
2025.8 (`hacs.json`: `"homeassistant": "2025.8.0"`); on versions before
2026.3 the bundled logo is simply not shown, everything else works as
usual.

The actual, active files therefore live in
`custom_components/cure_afvalbeheer/brand/`:

- `icon.png` (256×256)
- `icon@2x.png` (512×512)
- `logo.png` (256×256)
- `logo@2x.png` (512×512)

`logo-source.svg` in this folder is only the original source file (the
official Cure logo), kept around in case the PNGs ever need to be
regenerated — this file is not used by Home Assistant itself.
