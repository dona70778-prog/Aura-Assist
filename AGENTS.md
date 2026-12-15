# Aura Assist: guida per chi modifica il progetto

## Vincolo grafico prioritario

Prima di creare o modificare una tavola, aprire https://climatizzatorivis.lovable.app/#anteprima e confrontare le anteprime 03 (unità interna), 04 (unità esterna) e 19 (sequenza diagnostica) con il riferimento Aura Assist approvato. Seguire quella pagina in maniera illustrativa il più fedele possibile: lo spaccato realistico e dettagliato deve occupare la parte principale; collegare direttamente etichette e componenti; spiegare le verifiche anche con viste, frecce e primi piani pertinenti. Chiudere con una matrice visiva indizio / verifica successiva. Mantenere gerarchia e densità visiva simili, ma creare disegni e testi originali. Se un passaggio si capisce soltanto leggendo, la tavola non è pronta.

## Percorsi illustrati: base mobile

- Aprire `Prototipo/Aura-Assist-catalogo-15.html` per l’interfaccia approvata. Il prototipo precedente resta un riferimento e non va cancellato.
- Usare primi piani fotorealistici per mostrare pezzi e punti di osservazione. Conservare schemi dichiarati tali solo per spiegare flussi o confronti. I primi piani generici non definiscono la procedura del modello.
- Lotto 05-10: sorgenti, mete e criteri in `Sviluppo-percorsi/Lotto-05-10/PIANO-CATALOGO.md`. Aggiungere per lotti senza duplicare i sintomi e senza rimuovere i casi precedenti.
- Lotto 11-15: sorgenti e note in `Sviluppo-percorsi/Lotto-11-15/LOTTO-11-15.md`. Il catalogo riusa ricerca e categorie.
- Nel percorso mobile: spaccato realistico e richiami gialli A/B/C, selettore 1/2/3 e una sola verifica alla volta. Ogni tappa ha il dettaglio pertinente, la domanda, gli esiti e la prossima mossa. Su desktop lo spaccato può stare accanto alla verifica.
- Il generatore e la prova browser sono in `Sviluppo-percorsi`. Verificare sempre resa mobile e desktop, Indietro, Continua, reset e calcolo ripresa meno mandata.

## Mappe-stile: poster tecnico e pipeline JSON

- Le 15 mappe in stile poster nascono dal JSON, non a mano: `Sviluppo-percorsi/stile-inverter/mappe/NN.json` → `genera_mappe.py` produce `Prototipo/mappe-stile/NN.html` + `index.html`. Le varianti nuove del generatore si chiedono, non si scrivono dai workers.
- Immagini separate in `img/` (ritagli dal catalogo con `ritaglia_immagini.py`) e font Inter in `fonts/`: Android non ha Segoe UI e le pagine devono funzionare offline. Il vecchio catalogo resta indice e ricerca; le mappe nuove entrano come asset separati, mai al posto del catalogo.
- Grammatica di stile in `STILE-VISIVO.md`: banda superiore con numero e titolo, apertura a tre parti con il riquadro giallo «indizio chiave», barre di sezione, spaccato centrale con etichette gialle A/B/C/D, confronto a due condizioni, tre verifiche, tabella «se osservi → verifica successiva», riquadro verde e barra d'avvertenza finale. Il riferimento di stile è una traduzione della grammatica visiva, non una copia di asset o testi.
- Segnali documentati: mostrare solo segnali con manuale del produttore; il pattern generico più «consultare il manuale di modello» è sicuro. Cinque segnali utilizzabili: RUN LED 2× / TIMER LED 2× (Mitsubishi Electric, errore comunicazione), LED di funzionamento lampeggiante (Daikin generico), TIMER lampegg. + codice (protezione compressore Panasonic), verde fisso + rosso 1 lamppo (sensore interno MHI), simbolo «service» del boiler lampeggiante (Bosch/Worcester). Niente codici U4/E6/F28/H98/EA/F75 e niente conteggio dei flash.
- Nell'app Flutter: `assets/mappe-stile/`, `img/` e `fonts/` dichiarati in `pubspec.yaml`; il WebView ha i tab Catalogo ↔ Mappe. Ricaricare le mappe dopo ogni rigenerazione, mai copiarle a mano dentro `App-Android/assets/`.

## Build APK e release GitHub

- Compilazione: `C:\flutter\flutter\bin\flutter.bat build apk --release` (Flutter non è sul PATH). Il warning AGP su Gradle 9.3.1 è cosmetico. Verificare il bundle delle asset dentro l'APK dopo ogni build (`mappe-stile/` = 16 HTML + 56 JPG + inter.woff2).
- Keystore e `key.properties` restano fuori da git; `.gitignore` esclude `*.apk` e `App-Android/build/`, quindi l'APK arriva su GitHub solo come asset della Release. Lo stesso pacchetto e certificato per tutti gli aggiornamenti OTA del pulsante Aggiorna (`updates.dart`).
- Versione in `pubspec.yaml` (`1.0.2+3`) allineata al tag release; tag `v1.0.x` sul commit del build.: dal sintomo a un'osservazione o misura, poi alla verifica successiva. Non è un elenco generico di cause, un manuale utente, né un'app che assegna un guasto a partire da un solo dato. È un progetto separato da AppTecnico e iCarus Assist. Il catalogo browser resta la base dei contenuti; App-Android contiene il wrapper Flutter. Non creare o pubblicare una release senza una nuova richiesta. Conservare lo stesso pacchetto e certificato. Aggiornare insieme il catalogo italiano e quello inglese; mantenere il logo originale e il solo tasto Aggiorna collegato alle release GitHub ufficiali.

## Base da aprire prima di modificare
- `Tavole/Aura-Assist-mappa-confronto.png` è il riferimento grafico approvato. Confrontare con questa tavola prima e dopo ogni nuova impaginazione.
- `Tavole/Aura-Assist-MUZ-AP20VG.png` è un riferimento per il rigore dei dati di modello, non per sostituire lo spaccato realistico scelto.
- `Grafica/Aura-Assist-logo-metallizzato.png`: logo approvato. Non ridisegnarlo.
- `Prototipo/Aura-Assist-tavole-realistiche.html`: prototipo di consultazione, autosufficiente. Mantenere la possibilità di scegliere fra le tavole e di usarle offline, a parte i link ai manuali.
- `Tavole/Sorgenti/`: sorgenti SVG delle tavole. Editare il sorgente, poi rigenerare il PNG; non ritoccare a mano solo l'esportazione.
- Riferimento esterno di stile: [anteprime pubbliche di Climatizzatori Visivi](https://climatizzatorivis.lovable.app/#anteprima). Usarle per capire la struttura e il livello di dettaglio, non per copiare immagini, testi o il pacchetto in vendita.

## Struttura obbligatoria di ogni tavola
1. Intestazione Aura Assist, numero, titolo formulato come sintomo e contesto. Dichiarare marca e variante quando la tavola è specifica; altrimenti scrivere che è generica.
2. Una riga «Indizio chiave», con un'osservazione utile. Non formulare una diagnosi senza riscontri.
3. **A · Spaccato realistico** grande e centrale. Componente leggibile, con richiamo giallo, nome breve e linea che arriva al punto esatto. Le lettere A/B/C identificano i componenti; i numeri 1/2/3 identificano i passaggi. Non confonderli.
4. **Confronto visivo**, quando chiarisce una decisione: due viste con la stessa scala, colori e punto di vista. Esempio: mandata libera contro possibile ricircolo. Se è concettuale, segnalarlo e non inventare quote.
5. **B · Verifiche illustrate**, di norma in tre riquadri. Ogni riquadro ha un primo piano, una freccia o evidenziazione nel punto osservato e una frase operativa. Non usare foto decorative o sostituire i dettagli con solo icone. Immagini e disegni devono spiegare ciò che cambia.
6. **C · Se osservi → verifica successiva**. Usare esiti condizionali diversi, non tutti «chiama assistenza». Chiudere con il limite dell'interpretazione e la fonte.
7. Riquadro «Prima del ricambio» con avvertenza specifica. Non insegnare a ripetere un arresto di protezione, aprire un vano elettrico o intervenire senza procedura del modello.

## Impaginazione e interazione
- Palette blu notte, fondo ghiaccio, azzurro per misure o flussi e giallo per richiami. Struttura compatta: una tavola verticale, nessuna visuale affollata di righe di testo.
- Usare un formato sorgente SVG con testo e richiami separati dall'immagine. Come base: larghezza 1000 unità, margini laterali 35, titoli circa 50, testo principale 20–24, mai meno di 17 per note utili. Esportare PNG a larghezza almeno 1400 px.
- Nell'HTML, su telefono, impilare impianto e verifica senza scorrimento orizzontale. Lasciare visibili prese, mandata e terminali; non tagliarli con il ritaglio. Bottoni di almeno 44 px e nomi leggibili anche senza colore.
- I controlli 1/2/3 selezionano la verifica e il punto corrispondente; una risposta mostra il risultato e, quando ha senso, il prossimo controllo. Mantenere anche filtri, indietro e riavvio dov'erano già presenti; non introdurre salvataggi o invii dei dati.
- Il calcolatore usa **ripresa − mandata**; accetta la virgola decimale e non applica soglie universali. Esempio di prova: 27,5 e 25 danno 2,5 °C; con un campo vuoto non mostra un risultato numerico.

## Accuratezza e collaudo
- Per i modelli reali verificare posizione e nomenclatura sull'esploso e passaggi nel manuale ufficiale della stessa variante. Annotare produttore, modello, documento e pagina o sezione. Uno spaccato illustrativo non prova la posizione dei pezzi; dichiarare ogni semplificazione.
- Per codici e lampeggi distinguere segnale durante l'uso da richiamo della memoria. Non trasferire numeri o procedure fra modelli.
- Prima della consegna: renderizzare e guardare per intero il PNG, sia a grandezza piena sia ridotto, controllando testo tagliato, linee, numeri e bersagli. Verificare che ogni punto indicato giustifichi la sua verifica.
- Per l'HTML provare le tre tavole, i bottoni, almeno un esito per tappa e il calcolo, su larghezze telefono e desktop. Distinguere il collaudo della logica dal test in un browser o su un telefono; non dichiarare eseguiti quelli non fatti.
- Non cancellare le tavole precedenti o sovrascrivere file utente estranei. Indicare nei risultati quali tavole e sorgenti sono stati cambiati.
