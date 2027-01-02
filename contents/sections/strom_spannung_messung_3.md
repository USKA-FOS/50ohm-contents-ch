Nelle sezioni [sec:strommessung], [sec:spannungsmessung] e [sec:strom_spannung_messung_2] viene spiegato come misurare correttamente la corrente e la tensione e quali proprietà hanno le resistenze interne degli strumenti di misura. Se gli strumenti di misura non vengono collegati correttamente nel circuito, si ottengono letture errate o prive di senso o, nel peggiore dei casi, si può danneggiare lo strumento. Qui ci sono altre due domande che verificano la corretta misurazione della corrente e della tensione – sebbene in un contesto un po' più complesso.

---
<margin>
[picture:1003:a_strom_spannung_messung:Misura della potenza di un amplificatore (PA)]
</margin>

Una delle domande riguarda la misurazione della potenza di un amplificatore (Power Amplifier, PA). Conosciamo già la relazione $P = U \cdot I$: la potenza può essere determinata misurando la tensione e la corrente e poi moltiplicando i due valori. Nella figura [ref:a_strom_spannung_messung] a sinistra è collegata l'alimentazione elettrica sotto forma di alimentatore, al centro si trova il PA e a destra è collegato un altro utilizzatore, il trasmettitore (TRX). Se vogliamo determinare la potenza del PA, deve essere misurata esclusivamente la corrente che scorre nel PA.

[question:AI101]

Per l'altra domanda, ricordiamo le regole secondo cui i voltmetri devono sempre essere collegati in parallelo e gli amperometri sempre in serie. Ciò rende la domanda molto facile da risolvere.

[question:AI102]

---

Di seguito, vogliamo esaminare alcune caratteristiche e termini relativi alla misurazione che spesso vengono confusi o equiparati:

- Risoluzione
- Precisione di misura
- Tolleranza
- Errore di misura

---
<tip>
Consideriamo la *risoluzione* usando l'esempio di un orologio. Se l'orologio ha una visualizzazione delle ore e dei minuti, il tempo può essere indicato con una precisione di un minuto. Ma se sono le 13:03:10 o le 13:03:59 non si può leggere. *Un minuto* è quindi la *risoluzione minima* dell'orologio (di conseguenza, un orologio con una lancetta dei secondi ha una risoluzione minima di un secondo).
</tip>

La *risoluzione* indica la più piccola variazione della grandezza misurata che un apparecchio può ancora visualizzare. Esempio: un multimetro con una risoluzione di $\qty{0,1}{\volt}$ mostra sia per $\qty{10,51}{\volt}$ che per $\qty{10,53}{\volt}$ il valore $\qty{10,5}{\volt}$. La differenza tra i due valori è inferiore alla risoluzione. Un apparecchio con una risoluzione di $\qty{0,01}{\volt}$, invece, può distinguere entrambi i valori. La risoluzione è generalmente indicata dal produttore dello strumento di misura.

La *precisione di misura* di un apparecchio descrive quanto il valore visualizzato può al massimo discostarsi dal valore reale. Questa deviazione ammissibile è chiamata *tolleranza* e vale sia verso l'alto che verso il basso, ad esempio $\pm\qty{5}{\percent}$. La deviazione effettiva è chiamata *errore di misura*. Una semplice regola empirica è: maggiore è l'intervallo di misura che un apparecchio deve coprire, minore è generalmente la precisione della misurazione.

La precisione di misura dipende, tra l'altro, dalla resistenza interna dello strumento di misura, poiché questa influenza il risultato della misura.
Nella sezione [sec:strom_spannung_messung_2] si dice: un amperometro ha una resistenza interna molto bassa (idealmente $\qty{0}{\ohm}$), mentre un voltmetro ha una resistenza interna molto alta (idealmente $\qty{\infty}{\ohm}$). Qui vogliamo ora esaminare anche quanto accuratamente i nostri strumenti di misura possano rilevare la tensione effettivamente presente o l'intensità di corrente. Il valore misurato visualizzato infatti generalmente differisce dal valore reale – e ciò è dovuto alle resistenze interne non perfette degli strumenti di misura, che influenzano la misurazione.

---

Osserviamo lo schema equivalente di un voltmetro reale nella figura [ref:a_reale_spannungsmessung] per la seguente domanda d'esame. Oltre all'amperometro ideale, un voltmetro reale contiene una resistenza collegata in parallelo, ad esempio di $\qty{10}{\mega\ohm}$. Se questa resistenza fosse infinitamente grande, praticamente non esisterebbe – e avremmo uno strumento di misura ideale. Ciò significa, tuttavia, che in una misurazione reale della tensione scorre sempre una piccola corrente attraverso questa resistenza, che influenza il nostro risultato di misura. Immaginiamo, ad esempio, di voler misurare la tensione su un partitore di tensione: a causa della resistenza interna dello strumento di misura, il partitore di tensione viene leggermente caricato, quindi non misuriamo esattamente la tensione che uno strumento ideale mostrerebbe.

<margin>
[picture:1004:a_reale_spannungsmessung:Schema equivalente voltmetro reale]
</margin>

---

Similmente al voltmetro, si comporta anche l'amperometro. Un amperometro reale consiste nell'amperometro vero e proprio e in una piccola resistenza collegata in serie, su cui cade sempre una piccola tensione. Se questa resistenza fosse zero, praticamente non esisterebbe – e avremmo di nuovo lo strumento ideale.

<margin>
[picture:1007:a_reale_strommessung:Schema equivalente amperometro reale]
</margin>

---

[question:AI104]

<tip>
Nella domanda AI104, il suggerimento «Risoluzione minima $\qty{100}{\micro\volt}$» non è importante. Può essere risolta solo con l'aiuto della legge di Ohm.

Nella domanda AI103, i valori specifici di corrente e tensione non sono rilevanti per la soluzione.

Questi sono due bei esempi del fatto che non sempre tutti i valori forniti sono necessari per la soluzione.

</tip>

---

E come si comportano le caratteristiche che vengono calcolate dai valori misurati – come la potenza nel nostro esempio iniziale ($P = U \cdot I$) dopo una misurazione di corrente e tensione? Le singole grandezze misurate come corrente e tensione deviano dal valore reale a causa degli errori di misura, e queste deviazioni si propagano di conseguenza nel calcolo.

Esaminiamo un esempio concreto: supponiamo di voler determinare la potenza e misuriamo per questo una tensione continua e una corrente continua. Entrambi gli strumenti di misura mostrano valori che sono rispettivamente del cinque percento troppo bassi. Ora non si deve commettere l'errore di sommare semplicemente le deviazioni delle singole grandezze misurate. Attraverso la formula della potenza diventa chiaro che in questo caso gli errori si moltiplicano. Esaminiamolo nel dettaglio:

$U_\text{Misurata}=0,95 \cdot U_\text{Reale} \qquad \text{e} \qquad I_\text{Misurata}=0,95 \cdot I_\text{Reale}$

Calcoliamo la potenza con la nostra formula nota:

$P_\text{Misurata}=U_\text{Misurata} \cdot I_{Misurata}$

Ora sostituiamo i valori reali:

$P_\text{Misurata} = 0,95 \cdot U_\text{Reale} \cdot 0,95 \cdot I_\text{Reale} = 0,9025 \cdot U_\text{Reale} \cdot I_\text{Reale}$

Ciò significa che la potenza misurata è circa $\qty{9,75}{\percent}$ inferiore alla potenza effettiva, poiché $1-0,9025 \equiv \qty{9,75}{\percent}$. Con questa conoscenza, la seguente domanda d'esame è risolvibile.

[question:AI103]
