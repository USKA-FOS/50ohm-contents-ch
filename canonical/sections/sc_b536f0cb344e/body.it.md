Per la comunicazione tramite radiotelescrivente tra stazioni radioamatoriali esistono vari metodi. Affinché un collegamento possa stabilirsi, entrambi i partner di comunicazione devono utilizzare lo stesso metodo di trasmissione e gli stessi parametri. Questo vale ancora di più perché non a ogni metodo sono assegnate in modo univoco determinate gamme di frequenza.

%[photo:0:n_funkfernschreiben_telegraphie_20m:Telegrafia Morse, FT8 e FT4 nella banda dei $\qty{20}{\meter}$]
%[photo:0:n_funkfernschreiben_digimodes:Modalità digitali di uso comune di K1JT ingrandite nel diagramma a cascata]
%[photo:0:n_funkfernschreiben_olivia:Sezione di un'emissione Olivia nel diagramma a cascata]
%[photo:0:n_funkfernschreiben_fm:Immagine di esempio FM]
%[photo:0:n_funkfernschreiben_am:Immagine di esempio AM]
%[photo:0:n_funkfernschreiben_ft8:Un segnale FT8 a $\qty{1500}{\hertz}$ sopra la frequenza impostata]
%[photo:0:n_funkfernschreiben_ft8_20m:Diversi segnali FT8 in un canale SSB nella banda dei $\qty{20}{\meter}$]

A lato è illustrato il tipico svolgimento di un breve collegamento telegrafico. Con la tabella [ref:n_funkfernschreiben_abkuerzungen] è possibile decifrare il significato sottostante.

<qso>
CQ CQ CQ DE HB4CY HB4CY HB4CY PSE K
> HB4CY DE HB9ARK K
HB9ARK DE HB4CY = UR RST 599 599 = HB9ARK DE HB4CY K
> HB4CY DE HB9ARK = TNX RPRT, UR 479 479 BK
BK QSL = VY 73 DE HB4CY SK
> R 73 DE HB9ARK SK
</qso>

<webmargin>
| l: | X: |
| Abbreviazione | Significato |
| CQ | Chiamata generale (dall'inglese «Seek You») |
| QSL | Confermo la ricezione |
| R | Received (conferma di ricezione) |
| K | Invito a trasmettere |
| BK | Interruzione della trasmissione; Passaggio informale (dall'inglese «Break») |
| RPRT | Rapporto (dall'inglese «Report») |
| RST | Rapporto RST |
| UR | tu sei (nel senso di «il tuo segnale è», dall'inglese «you are») |
| DE | da |
| PSE | Per favore (dall'inglese «Please») |
| TNX | Grazie (dall'inglese «Thanks») |
| SK | Fine del collegamento (indicativo operativo; da non confondere con «Silent Key» per un radioamatore deceduto) |
| VY | molto (dall'inglese «very») |
| 73 | tanti saluti |
| = | Separatore |
[table:n_funkfernschreiben_abkuerzungen:Abbreviazioni operative in telegrafia]
</webmargin>

<tip>
Un elenco completo si trova in [sec:betriebliche_abkuerzungen].
</tip>

<indepth>
*Radiotelescrivente (Radio Teletype, RTTY)*

**Significato storico**

Il radiotelescrivente ha avuto storicamente una grande importanza nella trasmissione di messaggi. È stato utilizzato in particolare nel commercio internazionale, per prenotazioni alberghiere e aeree, presso agenzie di stampa e nelle telecomunicazioni militari.

Con il radiotelescrivente era possibile scambiare messaggi scritti tramite collegamenti radio tra partecipanti spazialmente molto distanti. Rappresentava quindi una forma precoce di trasmissione digitale di dati via radio.

Nell'uso linguistico inglese, il radiotelescrivente classico è indicato come *Radio Teletype (RTTY)*.

**Principio di funzionamento e modulazione**

RTTY utilizza il metodo di modulazione Frequency Shift Keying (FSK). In questo caso, vengono utilizzate due frequenze diverse per la trasmissione di informazioni digitali.

Alle due frequenze sono assegnati gli stati binari 0 e 1:

-   **Mark:** Frequenza per lo stato binario 1.
-   **Space:** Frequenza per lo stato binario 0.

La differenza tra le due frequenze è chiamata **Shift**.

I singoli bit di un messaggio vengono trasmessi uno dopo l'altro nel tempo. Durante la trasmissione, il segnale trasmesso cambia tra le due frequenze in base alla sequenza di bit da trasmettere.

Si distingue tra due realizzazioni tecniche:

-   **FSK diretto:** Il trasmettitore cambia immediatamente la sua frequenza di trasmissione tra Mark e Space.
-   **AFSK (Audio Frequency Shift Keying):** Vengono generate due diverse frequenze audio e trasmesse tramite un trasmettitore SSB. Attraverso la modulazione a banda laterale unica si ottiene il corrispondente spostamento di frequenza del segnale HF.

**Codifica dei caratteri**

Il RTTY classico utilizza il codice a 5 bit ITA2 (International Telegraph Alphabet No. 2), noto anche come codice Baudot.

Con cinque bit è possibile rappresentare 32 diverse combinazioni di codice. Questo non è sufficiente per rappresentare contemporaneamente lettere maiuscole, cifre e caratteri speciali.

Pertanto, ITA2 utilizza due set di caratteri:

-   **Letters:** Lettere maiuscole
-   **Figures:** Cifre e caratteri speciali

Tra questi due set di caratteri si passa tramite caratteri di controllo speciali (LTRS e FIGS).

RTTY trasmette i caratteri in modo asincrono. Ogni carattere è introdotto da un bit di start e terminato da bit di stop. Una tipica struttura di trasmissione consiste in:

-   1 bit di start (Space)
-   5 bit di dati
-   1,5 bit di stop (Mark)

La trasmissione avviene quindi non come un flusso di dati continuo e sincronizzato, ma ogni singolo carattere ha la propria struttura temporale. La figura [ref:Baudotzeichen] mostra l'implementazione della sequenza di bit di esempio `1 0 1 0 1` in due frequenze diverse.

[picture:10103:Baudotzeichen:Trasmissione seriale dei bit]

**Velocità di trasmissione**

La velocità di trasmissione è indicata in baud. Un baud corrisponde a un simbolo trasmesso al secondo.

Nel radioamatorismo sono particolarmente comuni le seguenti impostazioni:

-   45,45 baud
-   170 Hz Shift

È importante distinguere tra baud [sec:symbole_symbolrate] e caratteri al minuto. Con 45,45 baud e la tipica struttura del carattere RTTY (7,5 tempi di bit per carattere) si ottiene una velocità di trasmissione di circa 6 caratteri al secondo. Ciò corrisponde a circa 60 parole al minuto ed è adatto per la comunicazione diretta tra persone tramite una tastiera.

**Suscettibilità agli errori**

Il RTTY classico non ha una correzione degli errori integrata (Forward Error Correction, FEC). Nel protocollo di trasmissione vero e proprio non è previsto nemmeno un rilevamento degli errori.

Se un bit viene riconosciuto erroneamente a causa di interferenze, può immediatamente risultare un carattere errato. Particolarmente problematico è la perdita di un carattere di commutazione (LTRS o FIGS), poiché ciò può portare anche all'errata interpretazione dei caratteri successivi.

L'affidabilità della trasmissione dipende quindi essenzialmente dalla qualità del collegamento radio e dalla corretta impostazione del ricevitore o decodificatore.
</indepth>

[question:NE401]

Lo svolgimento di un collegamento telegrafico avviene sia nella telegrafia Morse che con il computer in modo simile alla radiotelefonia, ma con determinate abbreviazioni. Queste abbreviazioni semplificano lo svolgimento e abbreviano la durata della trasmissione. Esistono anche i cosiddetti gruppi Q. Si tratta di abbreviazioni uniformi a livello mondiale di tre lettere, che iniziano sempre con la lettera Q. Su questo torneremo nel capitolo Gruppi Q e Locator.

[question:BB101]

---

%Creare una casella di approfondimento con il 2° significato di SK (deceduto). Questo esiste già in un'altra sezione. Copiare da lì. ARK: basta in un punto.

Esistono anche metodi di trasmissione digitale in cui lo svolgimento avviene diversamente. FT8 o FT4 funzionano ad esempio anche in condizioni radio avverse, cioè quando al ricevitore rispetto al rumore di fondo può essere raggiunta solo una bassa intensità del segnale. Tuttavia, con i metodi citati possono essere trasmessi solo pochissimi caratteri per trasmissione. Di conseguenza, lo svolgimento è ancora più compatto. Altri metodi digitali non trasmettono affatto testi, ma ad esempio immagini o video, con uno svolgimento operativo adattato a queste circostanze. Su questo però non si entra nell'esame.

[question:BE112]
[question:BB109]
[question:BB110]
[question:BB108]

---

## Modalità operative digitali moderne

RTTY è un metodo di trasmissione digitale relativamente semplice, in cui le informazioni vengono trasmesse tramite la commutazione tra due frequenze. Ha una larghezza di banda ridotta ed è tecnicamente relativamente semplice da realizzare.

Nel radioamatorismo oggi, oltre al classico RTTY, vengono utilizzate varie modalità operative digitali moderne. Utilizzano metodi di modulazione più complessi e meccanismi per la correzione degli errori o per la ripetizione di trasmissioni di dati errate. Ciò consente una comunicazione più affidabile anche in condizioni di propagazione difficili.

---

Due esempi sono:

**JS8Call**

JS8Call è un'applicazione di comunicazione digitale basata su FT8. Utilizza, come FT8, una modulazione FSK multitone (8-GFSK) e una potente correzione degli errori.

A differenza di FT8, sviluppato principalmente per brevi collegamenti radio standardizzati e lo scambio di informazioni sulle stazioni, JS8Call consente lo scambio di messaggi di testo formulati liberamente. Ciò rende possibile anche una comunicazione da tastiera a tastiera.

---

**VARA HF / VARAC**

VARA HF è un modem software per la trasmissione digitale di dati in onde corte. Utilizza metodi di modulazione adattivi e adatta i parametri di trasmissione alle attuali caratteristiche del canale radio.

Una caratteristica essenziale è il metodo ARQ (Automatic Repeat reQuest): se i blocchi di dati non vengono ricevuti correttamente, la stazione corrispondente ne richiede la ritrasmissione.

VARAC è un'applicazione di chat che utilizza il modem VARA per la comunicazione tra stazioni radio. Con essa possono essere trasmessi anche piccoli file.
