Nel seguente paragrafo vengono descritti i singoli passi di una catena di trasmissione e ricezione. La figura [ref:a_sdr_sender] mostra a titolo di esempio un trasmettitore SDR per la comunicazione vocale. Nel primo passo, il segnale del microfono viene digitalizzato da un convertitore A/D. Il segnale digitale viene poi compresso da un codificatore di sorgente per ridurre la larghezza di banda necessaria. Nel passo successivo, un codificatore di canale aggiunge intenzionalmente ridondanza al segnale compresso, in modo che gli errori di trasmissione possano essere rilevati e corretti. I dati codificati vengono infine convertiti in simboli da un mappatore e poi modulati da un modulatore I/Q. La catena di trasmissione si conclude con un amplificatore di potenza e l'antenna, attraverso la quale il segnale viene irradiato.

<margin>
[picture:1062:a_sdr_sender:Trasmettitore SDR per comunicazione vocale]
</margin>

<indepth>
**FPGA**
indica un circuito integrato chiamato **F**ield **P**rogrammable **G**ate **A**rray. Si tratta di un componente hardware programmabile.
</indepth>

I blocchi evidenziati in blu nella figura [ref:a_sdr_sender] rappresentano i passi di elaborazione del segnale, che possono essere implementati, ad esempio, puramente via software o con l'aiuto di un FPGA. L'ordine di questi passi di elaborazione per un trasmettitore è sempre il seguente e dovrebbe essere ben memorizzato per le domande d'esame:

1. Codificatore di sorgente: comprimere i dati
2. Codificatore di canale: aggiungere ridondanza per il rilevamento e la correzione degli errori
3. Mappatore: mappare i dati binari su simboli, ad esempio ampiezza e fase per QAM

[question:AF626]
[question:AF627]

---

Per un ricevitore, il tutto funziona al contrario: l'antenna riceve il segnale, che viene amplificato da un amplificatore di potenza. Successivamente avviene la demodulazione da parte di un demodulatore I/Q per estrarre i simboli. Il de-mappatore assegna nuovamente questi simboli ai dati binari originali. Quindi, il decodificatore di canale assume il compito di rilevare e correggere gli errori che potrebbero essersi verificati durante la trasmissione. Infine, il decodificatore di sorgente decomprime i dati per ripristinare il segnale originale, che viene poi riconvertito in un segnale analogico da un convertitore D/A e può essere emesso, ad esempio, attraverso un amplificatore su un altoparlante.

Riassumiamo l'elaborazione digitale del segnale nel ricevitore nei seguenti tre passi:

1. De-mappatore: mappare i simboli sui dati binari
2. Decodificatore di canale: rilevare e correggere gli errori
3. Decodificatore di sorgente: decomprimere i dati

<margin>
[picture:1063:a_sdr_empfänger:Ricevitore SDR per comunicazione vocale]
</margin>

[question:AF628]
[question:AF629]
