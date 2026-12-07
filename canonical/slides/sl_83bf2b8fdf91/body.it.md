%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen

* *Classe A dell'amplificatore*: Può amplificare l'intero segnale
* *Classe B dell'amplificatore*: La metà del segnale viene amplificata bene
* *Classe A/B dell'amplificatore*: Combinazione di A e B con guadagno di poco più della metà del segnale
* *Classe C dell'amplificatore*: Meno della metà del segnale viene amplificata bene

<fragment>
Le classi degli amplificatori sono determinate dalla scelta del punto di funzionamento
</fragment>

<note>
Le designazioni con lettere risalgono a una prima classificazione sistematica degli amplificatori a valvole e a transistor
</note>
---
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caratteristica di un transistor con punti di funzionamento]
</left>
<right>
* La caratteristica del transistor mostra la relazione tra segnale di ingresso e segnale di uscita
* Tensione base-emettitore o tensione gate-source e corrente di collettore o corrente di drain
* Nelle regioni lineari la variazione è proporzionale
* Altre regioni sono non lineari
</right>
---
### Punto di funzionamento

* Funzionamento ottimale con scelta ottimale del punto di funzionamento sulla caratteristica
* Il punto di funzionamento è determinato dalla tensione di polarizzazione sulla base o sul gate
* Il guadagno agisce quindi attorno al punto di funzionamento desiderato

---
### Corrente di riposo

* La corrente di riposo risulta dalla scelta del punto di funzionamento
* Scorre anche senza segnale di ingresso
* Influenza l'efficienza di un amplificatore
* Aumenta la potenza dissipata termica
* Riduce il rendimento

--- style="font-size: smaller;"
### AP1
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caratteristica di un transistor con punti di funzionamento]  
</left>
<right>
* Funzionamento in classe C dell'amplificatore
* senza tensione di polarizzazione
* corrente di riposo zero
* rendimento circa $\qtyrange{80}{87}{\percent}$
* elevato contenuto di armoniche
</right>
--- style="font-size: smaller;"
### AP2
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caratteristica di un transistor con punti di funzionamento]  
</left>
<right>
* Funzionamento in classe B dell'amplificatore
* Bassa tensione di polarizzazione fino all'insorgere della corrente di collettore
* corrente di riposo quasi zero (bassa)
* rendimento fino a $\qty{80}{\percent}$
* basso contenuto di armoniche
</right>
--- style="font-size: smaller;"
### AP3
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caratteristica di un transistor con punti di funzionamento]  
</left>
<right>
* Funzionamento in classe A/B dell'amplificatore
* Tensione di polarizzazione più alta rispetto alla classe B, ma inferiore rispetto alla classe A
* corrente di riposo maggiore rispetto alla classe B, ma significativamente inferiore rispetto alla classe A
* rendimento tra $\qty{50}{\percent}$ e $\qty{80}{\percent}$
* basso contenuto di armoniche
</right>
--- style="font-size: smaller;"
### AP4
<left>
[picture:377:a_kennlinien_transistor_arbeitspunkt:Caratteristica di un transistor con punti di funzionamento]  
</left>
<right>
* Funzionamento in classe A dell'amplificatore
* L'altezza della tensione di polarizzazione è scelta in modo che la corrente di riposo raggiunga circa $\qty{50}{\percent}$ del valore massimo consentito
* rendimento circa $\qty{40}{\percent}$
* contenuto di armoniche molto basso
</right>
---
[question:AD416]
---
[question:AD419]
---
[question:AD420]
---
[question:AD421]
---
### Potenza d’uscita

* Conoscendo il punto di funzionamento, il rendimento è noto
* Calcolare la potenza in corrente continua
* La potenza d’uscita è il prodotto della potenza in corrente continua per il rendimento

---
[question:AD424]
---
#### Procedimento di soluzione
* dati: $U=\qty{50}{\volt}$
* dati: $I = \qty{2}{\ampere}$
* dati: $\eta_\text{A} \approx \qty{40}{\percent}$
* richiesto: $P_\text{ab}$

<fragment>
$P_\text{zu} = U \cdot I = \qty{50}{\volt} \cdot \qty{2}{\ampere} = \qty{100}{\watt}$
</fragment>
<fragment>
$\eta_\text{A} = \frac{P_\text{ab}}{P_\text{zu}} \Rightarrow P_\text{ab} = \eta_\text{A} \cdot P_\text{zu} = 0,4 \cdot \qty{100}{\watt} = \qty{40}{\watt}$
</fragment>
---
[question:AD425]
---
#### Procedimento di soluzione
* dati: $U=\qty{50}{\volt}$
* dati: $I = \qty{2}{\ampere}$
* dati: $\eta_\text{C} \approx \qty{85}{\percent}$
* richiesto: $P_\text{ab}$

<fragment>
$P_\text{zu} = U \cdot I = \qty{50}{\volt} \cdot \qty{2}{\ampere} = \qty{100}{\watt}$
</fragment>
<fragment>
$\eta_\text{C} = \frac{P_\text{ab}}{P_\text{zu}} \Rightarrow P_\text{ab} = \eta_\text{C} \cdot P_\text{zu} = 0,85 \cdot \qty{100}{\watt} = \qty{85}{\watt}$
</fragment>
---
[question:AD418]
---
[question:AD417]
---
### Funzionamento SSB

* È necessario un guadagno lineare
* Guadagno in classe A, A/B o B
* In caso di sovraeccitazione si verificano distorsioni del segnale $\rightarrow$ splatter sulle frequenze adiacenti

---
[question:AD422]
---
[question:AJ218]
---
[question:AD423]
---
### Classe C

* Il punto di funzionamento non lineare genera armoniche
* Devono essere successivamente soppresse mediante filtraggio
* Schermatura mediante un contenitore metallico

---
[question:AF402]
---
[question:AF403]
