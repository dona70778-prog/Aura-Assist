# Aura Assist

Progetto separato per consultare i guasti dei climatizzatori con tavole illustrate. Stato: prototipo web offline collaudato; app Android v1.0.0 pubblicata come [Release GitHub](https://github.com/dona70778-prog/aura-assist/releases/tag/v1.0.0) su richiesta esplicita (13/12/2026).

## App Android

`App-Android/` contiene il wrapper Flutter + WebView del catalogo approvato. L'APK firmato v1.0.0 (`AuraAssist-Android-v1.0.0.apk`, 52,5 MB) è allegato alla Release; il keystore di firma resta solo sul PC e non va pubblicato. Build e aggiornamento del contenuto: `App-Android/README.md`.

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
