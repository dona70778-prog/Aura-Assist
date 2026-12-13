# Stile visivo: Aura Assist

Riferimento approvato da Dona: Tavole/Aura-Assist-mappa-confronto.png.

- Palette: blu notte e fondo ghiaccio, con richiami gialli per le etichette; logo metallizzato esistente.
- Spaccato realistico, non un'icona o una foto decorativa. Nomi e richiami puntano ai componenti corretti.
- Primi piani di ciò che va osservato. Quando aiuta la diagnosi, affiancare condizioni diverse con lo stesso punto di vista e colori coerenti.
- Sequenza illustrata, tabella breve indizio / verifica successiva e avvertenza prima di scegliere un ricambio.
- Per modelli reali, usare esploso e manuale ufficiali della stessa variante per collocare i componenti e descrivere le verifiche. Separare le illustrazioni generiche dalle tavole di modello e dichiarare le semplificazioni.
- Non copiare le tavole commerciali. Il prototipo non è un APK. Prima completare contenuti utili, poi valutare Android.

## Grammatica visiva del riferimento inverter

Osservata il 13/12/2026 su https://climatizzatorivis.lovable.app (anteprime 03 unità interna, 04 unità esterna, 19 sequenza diagnostica). Si riprende l'impaginazione, non immagini, testi o marchi.

Ordine dei blocchi, dall'alto:

1. Fascia alta piena: riquadro con il numero della tavola, nome del sistema in maiuscoletto, etichetta dell'area a destra.
2. Titolo grande, molto compatto, con riga sfumata sotto e sottotitolo breve.
3. Riga di apertura a tre parti: riquadro "cosa descrive", spaccato del prodotto su fondo ghiaccio, riquadro giallo "indizio chiave".
4. Barre di sezione blu con icona in un quadratino chiaro e titolo bianco (A, A1, B, C).
5. Spaccato centrale grande, etichette gialle con lettera, nome breve, descrizione di una riga e linea che termina con un punto sul componente.
6. Confronto fra due condizioni, stessa scala, stesso punto di vista, didascalia che dice cosa confrontare.
7. Tre verifiche in fila: primo piano fotografico, numero nel cerchio, etichetta, titolo e frase operativa.
8. Tabella "se osservi / verifica successiva", intestazione blu notte, righe alternate.
9. Riquadro verde con spunte per ciò che va raccolto o verificato prima di decidere.
10. Barra gialla finale "prima del ricambio".

Token usati nella demo (approssimati dal riferimento, adattati al marchio Aura):

- Blu notte `#0b2135`, blu barra `#0d2a45` → `#1c628f`, azzurro misure `#2f8fbf`, fondo ghiaccio `#eef6fa`.
- Giallo richiami `#f5c518`, fondo etichetta `#fff8dd`, bordo `#e9bf37`; verde esiti `#17945a`; rosso solo per segnalazioni.
- Testo principale `#12314a`, secondario `#5b7488`; bordi `#d3e2ec`; raggi 16–20 px; ombra morbida.
- Titoli 800/900 con spaziatura negativa, corpo 13–16 px, mai sotto 12 px nelle note.

Regole:

- Giallo solo per "guarda qui" e per l'avvertenza finale. Verde solo per conferme. Non mischiare i due significati.
- Lettere A/B/C per i componenti, numeri 1/2/3 per i passaggi: non scambiarli.
- Su telefono le etichette gialle diventano pastiglie sotto lo spaccato, con i punti numerati sull'immagine; nessuno scorrimento orizzontale.

## Tavole senza spaccato

Quando l'illustrazione approvata nel catalogo è una vista esterna (mantello chiuso, unità esterna, telecomando), la sezione A si intitola **"A · Dove guardare, senza smontare"** e i richiami indicano solo parti visibili o il punto in cui si trova il componente. Campo `sezioneA` nel JSON; senza quel campo resta il titolo con "spaccato".

## Dati e misure

- Nessuna soglia numerica inventata: salti termici, durate di sbrinamento e tempi di asciugatura si citano solo se il catalogo li riporta, altrimenti "riferimento del modello".
- Un esempio numerico va dichiarato come esempio, mai come valore valido per tutti i modelli.
- Aree toccabili e icone di sezione almeno 44 px; i numeri sulle card sono decorativi (`aria-hidden`) e non contano come area toccabile.
- Le pastiglie dei componenti restano nell'albero di accessibilità anche su desktop (nascoste solo alla vista), perché le etichette gialle sono `aria-hidden`.
- Una sola verifica per schermata: titolo, primo piano, frase operativa.

Demo di applicazione: `Prototipo/Aura-Assist-stile-inverter.html`, generata da `Sviluppo-percorsi/stile-inverter/genera_stile.py` (estrae spaccato e primi piani dal sorgente SVG approvato, nessun ritaglio manuale). Non è ancora integrata nei 15 percorsi.
