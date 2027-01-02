## Transistor bipolare


[picture:864:a_bauelemente_bipolartransistor:Schema di un transistor bipolare npn e pnp con collettore (C), base (B) ed emettitore (E)]

* Tre zone a semiconduttore
* Drogate alternativamente di tipo n e p
* Transistor npn e transistor pnp

---
[question:AC503]
---
[question:AC504]
---
### Controllo della corrente e fattore

* La tensione base-emettitore $U_{\textrm{BE}}$ controlla la corrente di collettore $I_{\textrm{C}}$ in modo esponenziale
* In un transistor bipolare scorre sempre una corrente di base $I_{\textrm{B}}$ che dipende esponenzialmente da $U_{\textrm{BE}}$
* Il fattore $B$ è il *fattore di amplificazione di corrente* del transistor
* Si aggira intorno a 20–500

<fragment>
$B = \frac{I_{\textrm{C}}}{I_{\textrm{B}}}$
</fragment>

<note>
Un fattore più alto richiede una corrente di base più piccola per controllare una corrente di collettore maggiore
</note>
---
[question:AC501]
---
### Transistor bipolare in conduzione

* Scorre una corrente di collettore significativa
* Il diodo base-emettitore è in polarizzazione diretta
* Il diodo collettore-base è in polarizzazione inversa, così che nessun portatore di carica dal collettore possa raggiungere la base

---
[question:AC505]
---
[question:AC515]
---
#### Procedimento di soluzione
* Il valore di $R_1$ imposta la corrente di base $I_B$
* $I_B$ è 298 volte più piccola di $I_C$
* Per la tensione su $R_1$ si deve sottrarre la caduta sul transistor

---
* dati: $U = \qty{12}{\volt}$
* dati: $I_{\textrm{C}} = \qty{5}{\milli\ampere}$
* dati: $B = 298$
* dati: $U_{\textrm{BE}} = \qty{0,6}{\volt}$
* richiesto: $R_1$

<fragment>
$B = \frac{I_{\textrm{C}}}{I_{\textrm{B}}} \Rightarrow I_{\textrm{B}} = \frac{I_{\textrm{C}}}{B} = \frac{\qty{5}{\milli\ampere}}{298} = \qty{16,779}{\micro\ampere}$
</fragment>
<fragment>
$R_1 = \frac{U-U_{\textrm{BE}}}{I_{\textrm{B}}} = \frac{\qty{12}{\volt} - \qty{0,6}{\volt}}{\qty{16,779}{\micro\ampere}} \approx \qty{680}{\kilo\ohm}$
</fragment>

<note>
Svantaggio di questo circuito è un fattore di amplificazione di corrente scarsamente controllato
</note>
---
[question:AC518]

--- style="font-size: smaller;"
#### Procedimento di soluzione
* dati: $U = \qty{10}{\volt}$, $I_{\textrm{C}} = \qty{2}{\milli\ampere}$, $B = 200$
* dati: $U_{\textrm{R2}} = \qty{0,6}{\volt}$, $I_{\textrm{R2}} = 10 \cdot I_{\textrm{B}}$
* richiesto: $R_1$

<fragment>
$B = \frac{I_{\textrm{C}}}{I_{\textrm{B}}} \Rightarrow I_{\textrm{B}} = \frac{I_{\textrm{C}}}{B} = \frac{\qty{2}{\milli\ampere}}{200} = \qty{10}{\micro\ampere}$
</fragment>
<fragment>
$U_{\textrm{R1}} = U - U_{\textrm{R2}} = \qty{10}{\volt} - \qty{0,6}{\volt} = \qty{9,4}{\volt}$
</fragment>
<fragment>
$I_{\textrm{R1}} = I_{\textrm{B}} + I_{\textrm{R2}} = I_{\textrm{B}} + 10 \cdot I_{\textrm{B}} = \qty{110}{\micro\ampere}$
</fragment>
<fragment>
$R_1 = \frac{U_{\textrm{R1}}}{I_{\textrm{R1}}} = \frac{\qty{9,4}{\volt}}{\qty{110}{\micro\ampere}} \approx \qty{85,5}{\kilo\ohm}$
</fragment>

---
### Stabilizzazione del punto di funzionamento

<left>
[picture:361:a_bauteile_arbeitspunkteinstellung:Circuito a transistor con partitore di tensione per la base]
</left>
<right>
* Il punto di funzionamento viene impostato tramite il partitore di tensione
* La corrente di shunt attraverso $R_2$ deve essere abbastanza alta affinché la corrente di base non influenzi significativamente il punto di funzionamento
</right>
<note>
La corrente di collettore dipende esponenzialmente dalla tensione base-emettitore; la tolleranza delle resistenze può avere grandi effetti sulla corrente di collettore. La forte dipendenza dalla temperatura nel transistor può influenzare la corrente di collettore.
</note>

---
[question:AC516]
---
#### Procedimento di soluzione
* La corrente di shunt attraverso $R_2$ è circa 10 volte maggiore della corrente di base $I_{\textrm{B}}$
* La corrente di base carica quindi solo leggermente il partitore di tensione → la tensione di base rimane pressoché costante
* Il punto di funzionamento rimane stabile anche se $B$ o la temperatura cambiano

---
[question:AC517]
---
#### Procedimento di soluzione

* $U_{\textrm{R2}}$ è uguale a $U_{\textrm{BE}} + U_{\textrm{RE}}$
* La corrente di collettore è determinata principalmente da $R_{\textrm{E}}$
* Circuito molto stabile

--- style="font-size: smaller;"
<left>
* dati: $U = \qty{10}{\volt}$
* dati: $I_{\textrm{C}} = \qty{2}{\milli\ampere}$
* dati: $B = 200$
</left>
<right>
* dati: $U_{\textrm{BE}} = \qty{0,6}{\volt}$
* dati: $U_{\textrm{RE}} = \qty{1}{\volt}$
* dati: $I_{\textrm{R2}} = 10 \cdot I_{\textrm{B}}$
</right>
* richiesto: $R_1$

<fragment>
$B = \frac{I_{\textrm{C}}}{I_{\textrm{B}}} \Rightarrow I_{\textrm{B}} = \frac{I_{\textrm{C}}}{B} = \frac{\qty{2}{\milli\ampere}}{200} = \qty{10}{\micro\ampere}$
</fragment>
<fragment>
$U_{\textrm{R2}} = U_{\textrm{BE}} + U_{R_{\textrm{E}}} = \qty{0,6}{\volt} + \qty{1}{\volt} = \qty{1,6}{\volt}$
</fragment>
<fragment>
$U_{\textrm{R1}} = U - U_{\textrm{R2}} = \qty{10}{\volt} - \qty{1,6}{\volt} = \qty{8,4}{\volt}$
</fragment>
<fragment>
$I_{\textrm{R1}} = I_{\textrm{B}} + I_{\textrm{R2}} = I_{\textrm{B}} + 10 \cdot I_{\textrm{B}} = \qty{110}{\micro\ampere}$
</fragment>
<fragment>
$R_1 = \frac{U_{\textrm{R1}}}{I_{\textrm{R1}}} = \frac{\qty{8,4}{\volt}}{\qty{110}{\micro\ampere}} \approx \qty{76,4}{\kilo\ohm}$
</fragment>

---
[question:AC519]
---
#### Procedimento di soluzione

* Nessuna corrente attraverso $R_1 \rightarrow$ nessuna tensione su $R_2$
* La base è al potenziale di massa $\rightarrow$ il transistor è senza corrente
* Nessuna caduta di tensione su $R_{\textrm{C}} \rightarrow$ il potenziale del collettore sale alla tensione di servizio

---
[question:AC520]
---
#### Procedimento di soluzione

* $R_2$ è senza corrente $\rightarrow$ la base è collegata alla tensione di servizio tramite $R_1$
* A causa del dimensionamento, la corrente di base è ora 11 volte superiore a quanto previsto
* La corrente di collettore aumenterà fortemente $\rightarrow$ la caduta di tensione su $R_{\textrm{C}}$ aumenta notevolmente
* $U_{\textrm{CE}}$ scende al valore di saturazione di circa $\qty{0,1}{\volt}$

---
## Transistor a effetto di campo (FET)

[picture:271:a_bauelemente_fet:Simboli di circuito per transistor a effetto di campo]

* Struttura diversa
* Presenta un canale a semiconduttore
* Il flusso di corrente è controllato da un campo elettrico
* Quindi è controllato in tensione

<note>
La linea verticale simboleggia il canale, che è contattato da drain (in alto) e source (in basso); a sinistra c'è il gate e la freccia ricorda un diodo
</note>
---
[question:AC502]
---
[question:AC506]
---
### Terminali del FET

* *Source*: sorgente dei portatori di carica nel canale
* *Drain*: scarico dei portatori di carica nel canale
* *Gate*: controlla il flusso dei portatori di carica nel canale

---
[question:AC513]
---
[question:AC512]
---
[question:AC514]

<note>
Sarebbe meglio: controlla la corrente del canale anziché la resistenza, poiché questo comportamento resistivo si verifica solo per piccole tensioni drain-source
</note>
---
### Tipologie di FET

* *FET a svuotamento*: senza tensione gate-source il FET è conduttivo
* *autobloccante*: senza tensione gate-source il FET è in interdizione
* *FET a canale n*: la corrente nel canale è trasportata da elettroni
* *FET a canale p*: la corrente nel canale è trasportata da lacune
* *JFET*: il gate è un diodo
* *FET a gate isolato*: il gate è una struttura a condensatore (ad es. MOSFET)

<note>
MOSFET: metal oxide semiconductor FET
</note>
---
### Simbolo di circuito del FET

<left>
[picture:273:a_bauelemente_selbstleitender_p_kanal_mosfet:MOSFET a canale p a svuotamento]
[picture:276:a_bauelemente_selbstsperrender_n_kanal_mosfet:MOSFET a canale n autobloccante]
</left>
<right>
* *a svuotamento*/*autobloccante*: gate continuo/tratteggiato
* *canale p*/*canale n*: la freccia punta lontano dal/verso il canale
* *Gate isolato* (MOSFET): gate e canale come condensatore
</right>

---
[question:AC507]
---
[question:AC508]
---
[question:AC509]
---
[question:AC510]
---
[question:AC511]
---
[question:AC521]
---
#### Procedimento di soluzione

<left>
* dati: $U_{\textrm{B}} = \qty{44}{\volt}$
* dati: $R_1 = \qty{10}{\kilo\ohm}$
* dati: $R_2 = \qty{1}{\kilo\ohm}$
* dati: $R_3 = \qty{2,2}{\kilo\ohm}$
* richiesto: $U_{\textrm{GS}}$
* Approccio: Partitore di tensione non caricato su $R_1$ e $R_2$, con $U_{\textrm{GS}} = U_{\textrm{R2}}$
</left>
<right>
<fragment>
$\begin{split} \frac{U_{\textrm{R2}}}{U_{\textrm{B}}} &= \frac{R_2}{R_1+R_2}\\ \Rightarrow U_{\textrm{R2}} &= \frac{R_2}{R_1+R_2} \cdot U_{\textrm{B}}\\ &= \frac{\qty{1}{\kilo\ohm}}{\qty{10}{\kilo\ohm}+\qty{1}{\kilo\ohm}} \cdot \qty{44}{\volt}\\ &= \frac{1}{11} \cdot \qty{44}{\volt} = \qty{4}{\volt} \end{split}$
</fragment>
</right>

---
[question:AC522]
---
#### Procedimento di soluzione

<left>
* dati: $U_{\textrm{B}} = \qty{44}{\volt}$
* dati: $R_1 = \qty{10}{\kilo\ohm}$
* dati: $R_3 = \qty{2,2}{\kilo\ohm}$
* dati: $U_{\textrm{GS}} = U_{\textrm{R2}} = \qty{2,8}{\volt}$
* dati: $U_{\textrm{B}} = U_{\textrm{R1}} + U_{\textrm{R2}}$
* richiesto: $R_2$
</left>
<right>
<fragment>
$\begin{split} \frac{U_{\textrm{R1}}}{U_{\textrm{R2}}} &= \frac{R_1}{R_2}\\ \Rightarrow R_2 &= R_1 \cdot \frac{U_{\textrm{R2}}}{U_{\textrm{R1}}}\\ &= R_1 \cdot \frac{U_{\textrm{R2}}}{U_{\textrm{B}}-U_{\textrm{GS}}}\\ &= \qty{10}{\kilo\ohm} \cdot \frac{\qty{2,8}{\volt}}{\qty{44}{\volt}-\qty{2,8}{\volt}}\\ &\approx \qty{680}{\ohm} \end{split}$
</fragment>
</right>
---
[question:AC523]
---
#### Procedimento di soluzione

* dati: $R_{\textrm{DSon}} = \qty{4}{\milli\ohm}$
* dati: $I = \qty{25}{\ampere}$
* richiesto: $P$

<fragment>
$P = I^2 \cdot R = (\qty{25}{\ampere})^2 \cdot \qty{4}{\milli\ohm} = \qty{2,5}{\watt}$
</fragment>

<note>
Il MOSFET si comporta come una resistenza ohmica
</note>

---
### Diodo di ricircolo

* Il relè è comandato tramite un transistor bipolare collegato in serie
* Il transistor si accende $\rightarrow$ la corrente scorre attraverso la bobina del relè
* Il transistor si spegne $\rightarrow$ la corrente nella bobina induce una tensione negativa sul transistor
* Può portare alla distruzione del transistor
* Prevenzione: collegare un *diodo di ricircolo* in parallelo al relè in polarizzazione inversa
* La tensione di induzione è limitata alla tensione del diodo

---
[question:AC524]