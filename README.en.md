# Aura Assist

[Italiano](README.md) · **English**

**An illustrated troubleshooting guide for air-conditioning technicians.** Start with a symptom, follow the visual checks and choose the next step from what you actually observe.

**[Open Aura Assist on iPhone](https://dona70778-prog.github.io/Aura-Assist/iphone/)** · [Download for Android](https://github.com/dona70778-prog/Aura-Assist/releases/latest)

On iPhone, open the link in Safari and select **Share → Add to Home Screen**. On first launch, stay online until you see “Catalogues and maps are ready offline.” The catalogue is available in Italian and English; the illustrated sheets are in Italian.

- **15 offline diagnostic paths** with annotated details, conditional outcomes and manufacturer references.
- **Search and categories** for cooling, heating, drainage, noise, air quality and controls.
- **Italian and English** in the Android app, including the illustrated paths.
- **Update** checks signed Android releases on GitHub. The catalogue works offline; updates and manufacturer manuals need a connection.

[Android downloads and release notes](https://github.com/dona70778-prog/aura-assist/releases)

## Screenshots and technical illustrations

**Search and categories.** The desktop catalogue example opens the outdoor-unit icing path, which distinguishes temporary frost from persistent ice. This overview shows the Italian catalogue.

[<img src="docs/immagini/catalogo.webp" alt="Aura Assist desktop catalogue with symptom search and the outdoor-unit icing diagnosis" width="940">](docs/immagini/catalogo.webp)

**One check at a time.** The indoor leak path pairs a cutaway with a close-up of the drip. The same check is shown in both languages.

| English | Italiano |
|:---:|:---:|
| [<img src="docs/immagini/condensate-en.webp" alt="English diagnosis: Indoor unit drips, with a cutaway and a close-up of the drip" width="350">](docs/immagini/condensate-en.webp) | [<img src="docs/immagini/condensa-it.webp" alt="Italian diagnosis: Gocciola dallo split, with the same cutaway and close-up" width="350">](docs/immagini/condensa-it.webp) |

**Original technical plate (Italian).** A generic outdoor-unit cutaway and a side-by-side comparison of unobstructed discharge and possible air recirculation.

[<img src="Tavole/Aura-Assist-mappa-confronto.png" alt="Original technical plate showing an outdoor unit, airflow, and three checks" width="650">](Tavole/Aura-Assist-mappa-confronto.png)

The screenshots show the actual catalogue at desktop and phone widths. For model-specific measurements and procedures, refer to the manufacturer's manual.

## Project layout

- `App-Android/`: Flutter Android app and the two offline catalogues.
- `Prototipo/Aura-Assist-catalogo-15.html`: standalone Italian web catalogue.
- `Tavole/`: original technical illustrations and editable SVG sources.

Aura Assist supports observation and documentation, not automatic fault identification. For actual procedures, measurements and status indicators, use the official manual for the exact model and variant.
