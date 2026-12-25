Nella modulazione a spostamento di fase (Phase-Shift Keying, PSK) i diversi simboli sono rappresentati da diverse posizioni di fase di una portante. L'ampiezza e la frequenza della portante rimangono invariate. Al passaggio da un simbolo al successivo, invece, la posizione di fase può cambiare.

La figura [ref:a_psk] mostra un segnale PSK nel corso del tempo. Ai confini dei simboli si riconosce che l'oscillazione continua con una diversa posizione di fase.

<margin>
[picture:705:a_psk:Modulazione a spostamento di fase (Phase-Shift Keying)]
</margin>

---

La forma più semplice è la modulazione a spostamento di fase binaria (Binary Phase-Shift Keying, BPSK). Qui sono disponibili due diverse posizioni di fase e quindi due possibili simboli. Ad esempio, si possono utilizzare le posizioni di fase $\qty{0}{\degree}$ e $\qty{180}{\degree}$ e assegnarle ai valori di bit $0$ e $1$. La figura [ref:a_psk_mapping] mostra un possibile mapping dei due valori di bit sui due simboli BPSK.

Poiché i due simboli differiscono solo per la loro posizione di fase e la loro ampiezza è uguale, i due punti nel diagramma di costellazione giacciono opposti su un cerchio.

<margin>
[picture:1101:a_psk_mapping:BPSK nel diagramma di costellazione]
</margin>

<indepth>
Pignoleria: In senso stretto, la BPSK con gli angoli $\qty{0}{\degree}$ e $\qty{180}{\degree}$ può anche essere considerata una tecnica ASK, in cui l'ampiezza del segnale portante viene commutata tra un valore negativo e uno positivo. Una moltiplicazione per $-1$ in un segnale sinusoidale provoca uno sfasamento di $\qty{180}{\degree}$:

$-\sin(\omega t)=\sin(\omega t+\qty{180}{\degree})$

Questo è un caso speciale. Tra l'altro, sarebbero possibili anche altri angoli di fase, ad esempio $\qty{90}{\degree}$ e $\qty{270}{\degree}$, le cui fasi dei simboli sarebbero anch'esse separate di $\qty{180}{\degree}$ l'una dall'altra.
</indepth>

[question:AE401]

---

Con più di due diverse posizioni di fase si possono rappresentare corrispondentemente più simboli. In questo modo è possibile combinare più bit in un unico simbolo.

---

Nella modulazione a spostamento di fase in quadratura (Quadrature Phase-Shift Keying, QPSK) sono disponibili quattro diverse posizioni di fase e quindi quattro possibili simboli. Poiché ci sono quattro possibili combinazioni di bit formate da due bit, con ogni simbolo possono essere trasmessi due bit.

Per confronto:

* BPSK: $\num{2}$ simboli → $\num{1}$ bit per simbolo
* QPSK: $\num{4}$ simboli → $\num{2}$ bit per simbolo
* 8-PSK: $\num{8}$ simboli → $\num{3}$ bit per simbolo

[question:AE402]

Osserviamo ora la QPSK nel diagramma di costellazione. I quattro possibili simboli hanno la stessa ampiezza, ma differiscono per la loro posizione di fase. Pertanto, tutti e quattro i punti del segnale giacciono su un cerchio. La figura [ref:a_qpsk] mostra un possibile mapping delle quattro combinazioni di bit $00$, $01$, $10$ e $11$ sui quattro simboli QPSK.

<margin>
[picture:1059:a_qpsk:Diagramma I/Q per un mapping QPSK]
</margin>

---

In questo esempio vengono utilizzate le seguenti posizioni di fase:

* $11$ corrisponde a $\qty{45}{\degree}$
* $01$ corrisponde a $\qty{135}{\degree}$
* $00$ corrisponde a $\qty{225}{\degree}$
* $10$ corrisponde a $\qty{315}{\degree}$

<margin>
La seguente applet illustra la modulazione digitale QPSK. In un sistema reale, il segnale è influenzato dal rumore e da altri disturbi. Di conseguenza, i punti del segnale ricevuto non si trovano esattamente sulle posizioni ideali, ma ne deviano sia in ampiezza che in fase. L'applet simula questo aggiungendo rumore. Le croci indicano i quattro simboli QPSK ideali. Ogni punto colorato è un valore ricevuto rumoroso. Il ricevitore lo assegna al simbolo più vicino. Le aree colorate di sfondo sono le regioni di decisione del ricevitore. Finché un valore ricevuto rumoroso si trova nell'area del simbolo originariamente trasmesso, il simbolo viene riconosciuto correttamente. Se un punto, a causa di un forte rumore, supera un confine verso un'area adiacente, il ricevitore decide per il simbolo sbagliato. Tuttavia, molti di questi errori possono essere corretti mediante codifica di canale. Ci occuperemo di questo in una sezione successiva.

[include:applet_qpsk]
</margin>

Le quattro posizioni di fase sono spostate l'una rispetto all'altra di $\qty{90}{\degree}$ ciascuna. Il ricevitore può determinare, in base alla posizione di fase rilevata, quale simbolo e quindi quale combinazione di bit è stata trasmessa.

L'assegnazione delle combinazioni di bit alle singole posizioni di fase non è definita in modo univoco. Inizialmente è importante solo che a ogni simbolo sia assegnata una combinazione di bit univoca.

Nella pratica, il mapping viene spesso scelto in modo che le combinazioni di bit dei punti del segnale adiacenti differiscano solo per un bit. Una tale assegnazione è chiamata *codice di Gray*. Se a causa del rumore viene rilevato per errore un punto del segnale adiacente, ciò spesso porta solo a un singolo errore di bit.

Il diagramma di costellazione rende così immediatamente visibile una differenza essenziale tra ASK e PSK: nell'ASK i simboli differiscono per la loro distanza dall'origine e giacciono generalmente solo sull'asse I positivo, mentre nella PSK differiscono per il loro angolo. Nella PSK, quindi, i punti del segnale giacciono su un cerchio con la stessa ampiezza.
