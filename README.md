# Aura Assist

**Italiano** · [English](README.en.md)

**Guida illustrata per tecnici della climatizzazione.** Parti dal sintomo, osserva i dettagli e scegli la verifica successiva in base a quello che trovi.

**[Apri Aura Assist su iPhone](https://dona70778-prog.github.io/Aura-Assist/iphone/)** · [Scarica per Android](https://github.com/dona70778-prog/Aura-Assist/releases/latest)

Su iPhone, apri il link in Safari e scegli **Condividi → Aggiungi alla schermata Home**. Al primo avvio, resta online finché appare «Cataloghi e mappe pronti anche senza rete». Il catalogo è in italiano e inglese; le tavole illustrate sono in italiano.

- **15 percorsi offline** con primi piani, esiti condizionali e riferimenti ai manuali del produttore.
- **Ricerca per sintomo e categoria**: raffreddamento, riscaldamento, condensa, rumore, qualità dell’aria e comandi.
- **Italiano e inglese** nell’app Android, incluse le diagnosi.
- **Aggiorna** cerca le versioni ufficiali su GitHub e, dopo i controlli, passa l’installazione ad Android. I manuali si aprono nel browser.

## App Android

[Download Android e note di rilascio](https://github.com/dona70778-prog/aura-assist/releases)

`App-Android/` contiene l’app Flutter e i cataloghi offline. La firma resta sul PC. Build, identità del pacchetto e aggiornamento del contenuto sono documentati in [App-Android/README.md](App-Android/README.md).

## Galleria

**Catalogo con ricerca e categorie.** La scheda sul ghiaccio distingue la brina sulla batteria da un accumulo che rimane dopo lo sbrinamento.

[<img src="docs/immagini/catalogo.webp" alt="Catalogo di Aura Assist: ricerca dei sintomi e scheda sul ghiaccio dell'unità esterna" width="940">](docs/immagini/catalogo.webp)

**Un controllo alla volta.** Nella diagnosi della perdita si vede prima lo spaccato dello split, poi il punto esatto da osservare. Sotto, la stessa scheda nelle due lingue.

| Italiano | English |
|:---:|:---:|
| [<img src="docs/immagini/condensa-it.webp" alt="Percorso italiano: Gocciola dallo split, con spaccato e primo piano della goccia" width="350">](docs/immagini/condensa-it.webp) | [<img src="docs/immagini/condensate-en.webp" alt="English diagnosis: Indoor unit drips, with a cutaway and a close-up of the drip" width="350">](docs/immagini/condensate-en.webp) |

**Tavola tecnica originale.** Uno spaccato dell’unità esterna con confronto tra mandata libera e possibile ricircolo dell’aria.

[<img src="Tavole/Aura-Assist-mappa-confronto.png" alt="Tavola illustrata: si ferma nelle ore più calde, spaccato annotato e tre verifiche" width="650">](Tavole/Aura-Assist-mappa-confronto.png)

Le schermate sono catture del catalogo a larghezza desktop e telefono. Le tavole sono esempi indicativi: per misure e procedure fa fede il manuale del modello.

## Da dove partire

- `Prototipo/Aura-Assist-catalogo-15.html`: interfaccia approvata, 15 diagnosi con percorsi a tappe, ricerca e filtri; collaudata su mobile (390 px) e desktop (1280 px) con 98 esiti.
- `Prototipo/Aura-Assist-tavole-illustrate.html`: prototipo precedente, resta come riferimento. Tre tavole interattive: arresto col caldo, mancato raffreddamento, perdita d'acqua. La prima ha uno spaccato generico.
- `Tavole/Aura-Assist-MUZ-AP20VG.png`: ultima tavola, specifica per Mitsubishi Electric MUZ-AP20VG. Non è ancora integrata nel prototipo.
- `Tavole/Aura-Assist-mappa-confronto.png`: tavola generica con confronto fra aria libera e possibile ricircolo.
- `Grafica/Aura-Assist-logo-metallizzato.png`: logo scelto, con volto e scie azzurre su acciaio spazzolato.
- `Riferimenti/Aura-Assist-indice-anteprime.html`: indice delle 20 anteprime pubbliche; contiene link, non le tavole commerciali.

## Come continuare

Progettare prima i contenuti, poi l'APK. Mantenere spaccati leggibili, richiami diretti, dettagli illustrati e una tabella con indizio e prossima verifica. Distinguere le tavole generiche da quelle validate per marca e variante. Per ogni tavola specifica registrare modello, documento ufficiale e pagina. Non generalizzare codici, lampeggi o distanze a modelli diversi. Non pubblicare né importare tavole commerciali.

Mitsubishi MUZ-AP20VG: [catalogo OBB839, pp. 2–3](https://library.mitsubishielectric.co.uk/pdf/download_full/3974#page=2) e [manuale OBH839, p. 20](https://library.mitsubishielectric.co.uk/pdf/download_full/3959#page=20), con [tabella del richiamo](https://library.mitsubishielectric.co.uk/pdf/download_full/3959#page=23) distinta dalla [tabella guasti durante l'uso](https://library.mitsubishielectric.co.uk/pdf/download_full/3959#page=25).
