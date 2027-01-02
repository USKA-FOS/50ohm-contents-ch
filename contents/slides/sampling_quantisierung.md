## Campionamento e quantizzazione

Nella digitalizzazione di un segnale analogico devono essere considerate due proprietà:

* **Quando** viene misurato il segnale?
  * Campionamento
  * a tempo continuo → a tempo discreto
* **Con quale precisione** viene rappresentato il valore misurato?
  * Quantizzazione
  * a valori continui → a valori discreti

<note>
Il campionamento e la quantizzazione sono due passaggi distinti.

Nel campionamento l'asse del tempo viene discretizzato: consideriamo il segnale solo in determinati istanti di campionamento.

Nella quantizzazione, invece, viene discretizzato l'asse dei valori: un valore misurato viene assegnato a uno di un numero finito di livelli possibili.
</note>

---

## Segnale analogico

[picture:408:a_wertkont_zeitkont:Segnale a valori continui e a tempo continuo]

* In ogni istante di tempo è presente un valore del segnale
* Il valore del segnale può assumere qualsiasi valore intermedio
* Un segnale analogico ideale è quindi *a tempo continuo* e *a valori continui*

--- style="font-size: smaller;"

## Campionamento

<left>
[picture:408:a_wertkont_zeitkont:Segnale a valori continui e a tempo continuo]
</left>
<right>
[picture:409:a_wertkont_zeitdisk:Segnale a valori continui e a tempo discreto]
</right>

<fragment>
* Il segnale viene campionato solo in determinati istanti di tempo
* I singoli valori campionati si chiamano *campioni*
* Da un segnale a tempo continuo si ottiene un segnale *a tempo discreto*
* I valori stessi possono inizialmente continuare ad assumere qualsiasi valore
</fragment>

<note>
Nel campionamento idealizzato, inizialmente cambia solo l'asse del tempo.

Prima del campionamento il segnale è definito in ogni istante. Dopo, esistono valori solo in determinati istanti di campionamento.

I singoli valori dei campioni a questo punto non devono ancora essere quantizzati. Per questo il segnale a destra è a tempo discreto, ma ancora a valori continui.
</note>

---

[question:AF601]

---

[question:AF603]

---

## Campionamento

* L'operazione di campionamento temporale è detta *campionamento*
* I singoli valori campionati si chiamano *campioni*
* Tra due campioni il segnale analogico può continuare a cambiare

<fragment>
Il campionamento significa quindi:

**a tempo continuo → a tempo discreto**
</fragment>

---

[question:AF606]

---

## Frequenza di campionamento

* La *frequenza di campionamento* o *frequenza di campionamento* indica quanti campioni per unità di tempo vengono acquisiti
* Unità: campioni per secondo

<fragment>
Esempio CD audio:

$\num{44100}$ campioni al secondo

corrispondono a

$\qty{44,1}{\kilo\sps}$
</fragment>

<note>
Più alta è la frequenza di campionamento, minore è la distanza temporale tra due campioni consecutivi.

Quale frequenza di campionamento sia almeno necessaria, lo tratteremo in seguito con il teorema di campionamento.
</note>

---

[question:AF615]

---

## Quantizzazione

* I valori di un segnale analogico possono assumere qualsiasi valore intermedio: *a valori continui*
* In digitale sono disponibili solo un numero finito di valori possibili: *a valori discreti*
* Un valore misurato deve essere assegnato a uno dei livelli disponibili

<fragment>
Questa operazione è detta *quantizzazione*.
</fragment>

<note>
Dopo il campionamento sappiamo in quali istanti osserviamo il segnale.

Ora dobbiamo ancora decidere con quale valore numerico digitale rappresentare il rispettivo valore analogico misurato.

Se il valore effettivo si trova tra due livelli possibili, viene assegnato a un livello appropriato.
</note>

--- style="font-size: smaller;"

## A valori continui e a valori discreti

<left>
[picture:410:a_wertdisk_zeitkont:Segnale a valori discreti e a tempo continuo]
</left>
<right>
[picture:411:a_wertdisk_zeitdisk:Segnale a valori discreti e a tempo discreto]
</right>

* Sinistra: i valori sono già discreti, il tempo è ancora continuo
* Destra: i valori e il tempo sono discreti

<fragment>
Dalla combinazione di **campionamento e quantizzazione** nasce la rappresentazione digitale di un segnale analogico.
</fragment>

<note>
La rappresentazione a sinistra serve principalmente a mostrare che la discretezza temporale e quella dei valori sono due proprietà indipendenti.

Per la digitalizzazione è particolarmente importante la rappresentazione a destra: dopo il campionamento e la quantizzazione esistono solo singoli campioni, che inoltre possono assumere solo un numero finito di valori possibili.
</note>

---

[question:AF602]

---

[question:AF604]

---

[question:AF605]

---

## Esempio pratico: Dimmer vs. interruttore a gradini

* Un dimmer analogico permette regolazioni di luminosità fini e senza gradini  
* Un interruttore a gradini (ad es. $\num{5}$ gradini) permette solo valori di luminosità fissi – i valori intermedi non sono possibili
* Quantizzazione: selezione del livello più adatto per rappresentare il valore analogico

---
## Riassunto

<left>
[include:quantisierung_und_sampling]
</left>
<right>
* Il campionamento determina **quando** viene considerato un valore
* La quantizzazione determina **quale valore digitale** ne risulta
* Solo entrambi i passaggi insieme danno un segnale a tempo discreto e a valori discreti
</right>

<note>
Con l'applet è possibile osservare insieme il campionamento e la quantizzazione.

La frequenza di campionamento influenza la distanza temporale dei campioni. La quantizzazione determina invece quali valori possibili i campioni possono assumere.

In questo modo è possibile ripercorrere insieme i due passaggi inizialmente indipendenti.
</note>