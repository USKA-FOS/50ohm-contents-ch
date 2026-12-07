<margin>
[picture:735:aufbau_sender:Diagramma a blocchi di un semplice trasmettitore]
</margin>

Nella figura [ref:aufbau_sender] viene mostrato da quali componenti si può costruire un trasmettitore AM. Alcuni dei blocchi li conosciamo già dal ricevitore, altri sono nuovi:
1. Microfono: Il microfono converte le onde sonore del parlato in oscillazioni elettriche a bassa frequenza. In alternativa, ad esempio per metodi di trasmissione digitali, si può utilizzare il segnale a bassa frequenza dall'uscita audio di un computer.
2. Amplificatore a bassa frequenza: Il segnale dal microfono o dal computer viene prima amplificato.
3. Mixer: Il mixer combina la portante ad alta frequenza generata dall'oscillatore (4) con l'oscillazione a bassa frequenza del microfono o del computer. Ciò fa sì che la portante ad alta frequenza venga modulata in ampiezza dal segnale vocale o di dati.
4. Oscillatore: L'oscillatore genera l'oscillazione ad alta frequenza con la frequenza su cui si desidera trasmettere, ad esempio $\qty{29,5}{\mega\hertz}$.
5. Filtro passa-banda: Poiché il mixer, a causa del suo funzionamento, genera oltre alle frequenze desiderate anche altre frequenze indesiderate, queste devono essere bloccate con un filtro di banda.
6. Amplificatore ad alta frequenza: Il segnale ad alta frequenza viene ora amplificato, in modo da disporre della potenza di trasmissione desiderata.
7. Filtro passa-basso: Poiché anche l'amplificazione può generare frequenze indesiderate, ora è necessario filtrare nuovamente.
8. Antenna: Il segnale ad alta frequenza viene ora inviato all'antenna e da questa irradiato come onda radio.

<indepth>
Quando un mixer combina due segnali, ciò corrisponde matematicamente a una moltiplicazione dei due segnali. Per questo motivo anche il simbolo di moltiplicazione si ritrova nel simbolo a blocchi per il mixer. Il funzionamento preciso di un mixer è trattato nella sezione [sec:mischer].
</indepth>

[question:NF401]
[question:NF403]

Per la domanda seguente è importante ricordare che un trasmettitore necessita di un oscillatore e di un mixer.

[question:NF402]

Un impianto radioamatoriale deve essere costruito e gestito secondo le regole tecniche generalmente riconosciute. Questo vale naturalmente in modo particolare anche per i trasmettitori.

[question:VD106]
