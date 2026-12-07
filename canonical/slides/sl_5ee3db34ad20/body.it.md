## Conversione A/D e D/A

* I *convertitori A/D* trasformano segnali analogici in valori digitali
* I *convertitori D/A* riconvertono valori digitali in segnali analogici
* Entrambi hanno solo un numero finito di valori possibili
* Una proprietà importante è quindi la loro *risoluzione*

<note>
I convertitori A/D e D/A costituiscono l'interfaccia tra il mondo analogico e quello digitale.

Il convertitore A/D genera campioni digitali da un segnale di ingresso analogico. Il convertitore D/A esegue l'operazione inversa e genera valori di tensione analogici a partire da valori digitali.
</note>

---
## Quantizzazione nel convertitore A/D

* Il convertitore A/D può generare solo un numero limitato di valori digitali
* I valori di ingresso analogici vengono quindi assegnati a livelli fissi
* I valori intermedi non possono essere rappresentati esattamente
* Ciò genera un *errore di quantizzazione*

<note>
Abbiamo già conosciuto la quantizzazione.

Un valore analogico effettivamente misurato spesso si trova tra due possibili livelli digitali. Il convertitore A/D deve assegnarlo a uno di questi livelli.

La deviazione che si crea tra il valore effettivo e quello rappresentato è chiamata errore di quantizzazione.
</note>

---

[question:AF607]

---
## Risoluzione di un convertitore A/D

* La risoluzione indica il numero di valori digitali distinguibili
* Viene solitamente espressa in *bit*
* $\qty{8}{\bit}$ → $\num{256}$ valori possibili
* $\qty{16}{\bit}$ → $\num{65536}$ valori possibili
* Più bit consentono una rappresentazione più fine dell'ampiezza del segnale

---
## Influenza della risoluzione

<left>
[picture:300:a_adc_4bit:Segnale sinusoidale digitalizzato da un convertitore A/D a 4 bit e successiva conversione D/A]
</left>
<right>
[picture:299:a_adc_12bit:Segnale sinusoidale digitalizzato da un convertitore A/D a 12 bit e successiva conversione D/A]
</right>

* $\qty{4}{\bit}$ → $\num{16}$ valori possibili
* $\qty{12}{\bit}$ → $\num{4096}$ valori possibili
* Risoluzione più alta → livelli di quantizzazione più piccoli

<note>
Qui è possibile confrontare direttamente l'influenza della risoluzione.

Con 4 bit sono disponibili solo 16 valori possibili. La gradazione è chiaramente visibile nel segnale ricostruito.

Con 12 bit sono già disponibili 4096 valori possibili. Il segnale ricostruito si avvicina quindi molto di più al segnale sinusoidale originale.

Grazie agli 8 bit aggiuntivi, il numero di livelli possibili aumenta di un fattore 256.
</note>

---

[question:AF608]

---
## Jitter

* I campioni dovrebbero essere acquisiti in istanti di tempo esattamente definiti
* Nella pratica, gli istanti di campionamento effettivi possono oscillare leggermente
* Queste deviazioni temporali sono chiamate *jitter*
* Il jitter può causare ulteriore rumore nel segnale digitalizzato

<note>
Non solo l'accuratezza dell'ampiezza misurata è importante, ma anche l'accuratezza dell'istante di campionamento.

Per questo il convertitore A/D necessita di un clock il più possibile stabile. Piccole fluttuazioni temporali di questo clock fanno sì che i campioni non vengano acquisiti esattamente negli istanti previsti.

Queste fluttuazioni sono chiamate jitter.
</note>

---

[question:AF621]

---
## Convertitore D/A

* Il convertitore D/A è la controparte del convertitore A/D
* Genera valori di tensione analogici a partire da campioni digitali
* Anche un convertitore D/A ha solo un numero finito di valori di uscita possibili
* La sua risoluzione è anch'essa espressa in bit

<note>
Nel convertitore D/A il processo avviene in direzione opposta.

Un valore numerico digitale viene assegnato a un determinato valore di uscita analogico. Anche qui la risoluzione determina quanti valori diversi possono essere generati.
</note>

---

[question:AF609]

---
## Intervallo di tensione e risoluzione

* Un convertitore D/A ha un intervallo di tensione definito
* Esempio: da $\qty{0}{\volt}$ a $\qty{1}{\volt}$
* Con $\qty{4}{\bit}$ sono disponibili $\num{2^4}=\num{16}$ livelli possibili
* In un convertitore D/A lineare questi sono distribuiti uniformemente sull'intervallo di tensione

---
## Passo

Con $\num{16}$ livelli ci sono $\num{15}$ distanze tra i livelli.

Per un intervallo di tensione da $\qty{0}{\volt}$ a $\qty{1}{\volt}$ si ottiene:

$\frac{\qty{1}{\volt}}{16-1}\approx\qty{67}{\milli\volt}$

<fragment>
Il passo è quindi di circa $\qty{67}{\milli\volt}$.
</fragment>

<note>
Qui bisogna notare che tra 16 possibili valori di tensione ci sono solo 15 distanze.

Corrisponde al noto problema dei paletti della recinzione: tra 10 paletti ci sono solo 9 spazi intermedi.

Perciò in questo esempio l'intervallo di tensione viene diviso per 15 e non per 16.
</note>

---

[question:AF611]

---

[question:AF610]

---
## Convertitori A/D e D/A nell'SDR

* I convertitori A/D digitalizzano segnali di ingresso analogici
* Successivamente i campioni possono essere elaborati digitalmente
* I convertitori D/A generano da questi, se necessario, nuovamente segnali analogici
* Questo principio è utilizzato in molti punti nei ricevitori e transceiver SDR

<note>
Un SDR è un tipico esempio dell'interazione tra conversione A/D, elaborazione digitale del segnale e conversione D/A.

Il segnale analogico viene prima digitalizzato. Successivamente possono essere eseguite digitalmente, ad esempio, filtraggio, demodulazione o modulazione. Se poi deve essere generato nuovamente un segnale analogico, viene utilizzato un convertitore D/A.
</note>

---
## Utilizzo dell'intervallo di valori

* Un piccolo segnale di ingresso utilizza solo una parte dei livelli disponibili
* Un segnale di ingresso troppo grande supera l'intervallo di valori rappresentabile
* I valori al di sopra del massimo non possono più essere rappresentati correttamente
* Il segnale viene troncato in questo punto

<fragment>
Questo effetto è chiamato *clipping*.
</fragment>

<note>
Per una digitalizzazione quanto migliore possibile, l'intervallo di valori disponibile dovrebbe essere utilizzato in modo sensato.

Se il segnale è molto piccolo, vengono utilizzati solo pochi dei livelli disponibili.

Se invece il segnale è troppo grande, il convertitore A/D raggiunge il suo valore massimo rappresentabile. Valori di ingresso ancora maggiori non possono più essere distinti. Le picchi del segnale appaiono quindi troncati.

Anche un convertitore D/A non può generare una tensione d’uscita al di fuori del suo intervallo di valori previsto.
</note>

---
## Influenza della risoluzione

* Alta risoluzione → molti possibili valori di ampiezza
* Bassa risoluzione → pochi possibili valori di ampiezza
* Più livelli consentono una digitalizzazione e ricostruzione più precisa
* L'intervallo di valori disponibile dovrebbe essere utilizzato nel modo migliore possibile

---

[question:AF613]

---

[question:AF612]

---

[question:AF614]
