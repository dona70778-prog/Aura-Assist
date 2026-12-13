# Aura Assist: percorsi illustrati

Apri `Aura-Assist-percorsi-taste.html` in Edge o Chrome. Il file funziona senza rete; l’apertura dei manuali online richiede una connessione.
La nuova schermata usa il logo metallizzato già scelto. Gli spaccati sono orientativi; per l’impianto reale consulta il manuale del modello.

Per mantenere il progetto sul PC: il file HTML va in `Prototipo`; il generatore Python, questo appunto e il test JS vanno in `Sviluppo-percorsi`.
Da quest’ultima cartella, `python crea-percorsi-taste.py` rigenera l’HTML nella stessa cartella, usando le fonti originali in `Prototipo` e `Tavole`. Il test JS va inserito in una copia di collaudo dopo gli script, in un listener di `load`; non nell’HTML da consegnare.
