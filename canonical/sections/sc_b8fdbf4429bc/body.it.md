Anche nel radioamatoriale vengono utilizzate molte tecniche di trasmissione digitale. Una molto semplice l'abbiamo già discussa. Nella telegrafia Morse con onda continua (CW) una portante viene accesa e spenta secondo un determinato ritmo. Ci sono quindi solo due livelli, $\qty{0}{\percent}$ e $\qty{100}{\percent}$ dell'ampiezza massima. La trasmissione è quindi digitale.

La telegrafia Morse è la più antica tecnica di trasmissione utilizzata nelle radiocomunicazioni. I primi trasmettitori radio non conoscevano altro metodo. L'unico modo per trasmettere informazioni era quello di accendere e spegnere ripetutamente il trasmettitore con un tasto. Al ricevitore questo si sente come un tono che si accende e si spegne secondo il ritmo dato.

Per trasmettere diversi caratteri, cioè lettere, cifre e segni di punteggiatura, si utilizza il codice Morse. Per ogni carattere è definita una specifica sequenza di toni brevi e lunghi. Nelle tabelle [ref:n_morsetelegrafie_morsecode_buchstaben], [ref:n_morsetelegrafie_morsecode_ziffern_satzzeichen] e [ref:n_morsetelegrafie_morsecode_spezial] si trova una parte del codice Morse. Un punto ([morse:e]) (pronunciato: «dit») rappresenta un tono breve e una linea ([morse:t]) (pronunciato: «dah») un tono lungo. La decodifica, cioè la traduzione dei toni in caratteri al ricevitore, avviene con le orecchie e il cervello - o al giorno d'oggi anche con il computer.

**Il Morse è una manipolazione temporalmente definita di una portante. L'informazione non nasce solo dal punto e dalla linea, ma anche dalle pause esattamente definite.**

I rapporti temporali di punto, linea e pause sono definiti come segue:

* Punto = 1 unità di tempo
* Linea = 3 unità di tempo
* Pausa tra gli elementi di un carattere = 1 unità di tempo
* Pausa tra due caratteri = 3 unità di tempo
* Pausa tra le parole = 7 unità di tempo

La «velocità» è espressa in parole al minuto [WPM] (Words Per Minute), dove il riferimento internazionale comune è la parola PARIS.

<webmargin>
Cliccando si sente il corrispondente carattere Morse.

| c: | l: | c: | l: | c: | l: |
|  |  |  |  |  |  |
| A | [morse:a] | K | [morse:k] | U | [morse:u] |
| B | [morse:b] | L | [morse:l] | V | [morse:v] |
| C | [morse:c] | M | [morse:m] | W | [morse:w] |
| D | [morse:d] | N | [morse:n] | X | [morse:x] |
| E | [morse:e] | O | [morse:o] | Y | [morse:y] |
| F | [morse:f] | P | [morse:p] | Z | [morse:z] |
| G | [morse:g] | Q | [morse:q] | Ä | [morse:ä] |
| H | [morse:h] | R | [morse:r] | Ö | [morse:ö] |
| I | [morse:i] | S | [morse:s] | Ü | [morse:ü] |
| J | [morse:j] | T | [morse:t] |  |  |
[table:n_morsetelegrafie_morsecode_buchstaben:Codice Morse (lettere)]
</webmargin>

<webmargin>
| c: | l: | c: | l: | c: | l: |
|  |  |  |  |  |  | 
| 0 | [morse:0] | 5 | [morse:5] | / | [morse:/] |
| 1 | [morse:1] | 6 | [morse:6] | . | [morse:.] |
| 2 | [morse:2] | 7 | [morse:7] | , | [morse:,] |
| 3 | [morse:3] | 8 | [morse:8] | ? | [morse:?] |
| 4 | [morse:4] | 9 | [morse:9] | - | [morse:-] |
|  |  |  |  | @ | [morse:@] |
[table:n_morsetelegrafie_morsecode_ziffern_satzzeichen:Codice Morse (cifre e segni di punteggiatura)]
</webmargin>

% TODO ARK: I prosigns bk, sk e irrung non funzionano ancora senza lo spazio fastidioso. Il programma morse.py nel generatore deve essere sostituito
% con quello indicato nell'issue xxx.

<webmargin>
| l: | l: |
|  |  |
| Interruzione (BK) | [morse:bk] |
| Separazione all'interno di un passaggio (BT,=) | [morse:=] |
| Fine del passaggio (AR)  | [morse:ar] |
| Fine della trasmissione (SK) | [morse:sk] |
| Errore, svista | [morse:correction] |
[table:n_morsetelegrafie_morsecode_spezial:Codice Morse (caratteri speciali, selezione)]
</webmargin>

Per molto tempo è stato prescritto in tutto il mondo che ogni radioamatore dovesse superare un esame di Morse prima di poter trasmettere in onde corte. Dagli anni '90 ogni paese può decidere autonomamente se richiedere un esame di Morse. Nella maggior parte dei paesi, come anche in Svizzera, non è richiesto alcun esame di Morse. Sebbene siano state inventate tecniche di trasmissione per la voce, le immagini e persino il video, la telegrafia Morse viene praticata ancora oggi nel radioamatoriale. Ha il suo fascino speciale, quello di comunicare in tutto il mondo con mezzi semplicissimi.

[question:VA304]

C'è una particolarità da considerare nella procedura operativa della telegrafia Morse: la scelta di una velocità adeguata. I caratteri Morse possono essere inviati a velocità diverse. Tuttavia, ci vuole molta pratica per essere in grado di ricevere anche caratteri Morse inviati velocemente. Pertanto, è importante fare attenzione a non sovraccaricare la stazione corrispondente con la velocità. È una buona regola empirica non inviare più velocemente dell'altra stazione e nemmeno più velocemente di quanto si possa ricevere. In questo modo si garantisce che tutti riescano a seguire.

<indepth>
Non è un caso che alle lettere frequenti (n, t, i, …) siano assegnati caratteri Morse brevi e a quelle rare (x, y, …) caratteri Morse lunghi.
Questo risparmia tempo nella trasmissione di un messaggio. Questo è anche chiamato compressione dei dati alla sorgente.
</indepth>

[question:BE117]
[question:BE118]
