<margin>
[picture:911:e_digitale_signalverarbeitung_blockschaltbild:Principio dell'elaborazione digitale del segnale]
</margin>

Negli ultimi 25 anni il mondo è cambiato enormemente dal punto di vista tecnologico. La potenza di calcolo dei computer è aumentata di molte volte e sempre più funzioni negli apparecchi tecnici vengono svolte da microchip in uno spazio minimo. Anni nei prossimi anni questo sviluppo continuerà a un ritmo rapido. Tutto ciò cambia il modo in cui vengono realizzati gli apparecchi, in particolare anche l'elaborazione del segnale nei moderni apparati radio. L'elaborazione digitale del segnale è ormai lo stato dell'arte e ogni apparecchio moderno si basa su questa tecnologia. In questo contesto, i processori digitali di segnale e il principio fondamentale dell'elaborazione digitale del segnale svolgono un ruolo essenziale.

L'elaborazione digitale del segnale non si trova solo nel campo della tecnica radio. Molti apparecchi, siano essi telefoni cellulari, impianti stereo, sistemi di imaging nel settore medico e praticamente tutte le applicazioni radio moderne beneficiano di questa affascinante tecnica. Permette di realizzare funzioni finora impensabili in questi apparecchi a costi contenuti.

Nel campo della tecnica radio, gli apparecchi che elaborano segnali mediante elaborazione digitale del segnale sono chiamati apparecchi SDR. In questi apparecchi almeno una parte dell'elaborazione del segnale è realizzata in software.

[question:EF603]

Per poter elaborare digitalmente segnali analogici continui, questi devono prima essere campionati mediante un convertitore analogico-digitale (convertitore A/D) e trasformati in valori digitali. In questo caso si parla di digitalizzazione del segnale d'ingresso analogico.

[question:EF602]

---
<margin>
[picture:411:e_digitale_signalverarbeitung:Rappresentazione semplice di un'onda sinusoidale da $\num{16}$ campioni e $\num{7}$ valori]
</margin>

In questo processo, il segnale analogico viene campionato a intervalli di tempo fissi e mappato in un intervallo di valori digitali (ad esempio da $\num{-128}$ a $\num{+127}$). Ogni valore rappresenta una determinata tensione del segnale misurata, dove in genere ai valori negativi corrispondono tensioni negative e ai valori positivi tensioni positive. Si può immaginare un po' come, ad esempio, una cinepresa che scatta immagini di una scena a intervalli fissi. In questo caso, le immagini acquisite hanno sempre una distanza temporale fissa rispetto all'immagine precedente e a quella successiva e rappresentano la scena momentanea a piccoli intervalli di tempo. Questo processo si chiama campionamento (in tedesco si potrebbe tradurre con il termine campionamento). I singoli valori del segnale misurati sono chiamati campioni. Nella prossima sezione esamineremo questo processo un po' più in dettaglio.

Dopo la conversione A/D, i campioni presenti come valori digitali possono essere ulteriormente elaborati a piacere mediante elaborazione digitale del segnale.

Dopo l'elaborazione digitale del segnale, si vorrà ricavare dai segnali elaborati digitalmente un segnale analogico, ad esempio per l'uscita tramite un altoparlante o per l'emissione tramite un'antenna. Per trasformare nuovamente i valori digitali in un segnale analogico, a questo punto è necessario un convertitore digitale-analogico (convertitore D/A), che rappresenta praticamente la controparte del convertitore A/D descritto in precedenza. Il convertitore D/A riconverte i valori digitali in valori di tensione analogici e permette così la ricostruzione di un segnale analogico dai valori digitali.

[question:EF601]