## Filtri nella conversione A/D e D/A

[picture:1131:a_adc_dac_filter:Conversione A/D e D/A con filtro anti-aliasing e filtro di ricostruzione]

* Prima del convertitore A/D: *filtro anti-aliasing*
* Dopo il convertitore D/A: *filtro di ricostruzione*
* Entrambi i filtri sopprimono componenti di frequenza indesiderate

<note>
La figura mostra l'intera catena del segnale da un segnale di ingresso analogico, passando per l'elaborazione digitale del segnale, fino al ritorno a un segnale di uscita analogico.

Prima del convertitore A/D si trova il filtro anti-aliasing. Dietro il convertitore D/A si trova il filtro di ricostruzione.

Perché sono necessari entrambi i filtri, lo esaminiamo ora più in dettaglio.
</note>

---

## Aliasing nel convertitore A/D

* Per il campionamento vale: $f_\mathrm{S}>2\cdot f_\mathrm{max}$
* All'ingresso possono essere presenti anche frequenze più alte indesiderate
* Se la frequenza di campionamento è troppo bassa per queste, si generano frequenze apparenti
* Queste vengono chiamate *alias*

<note>
Tramite un'antenna riceviamo di solito non solo il segnale desiderato, ma molte altre componenti di frequenza.

Se la frequenza di campionamento per una di queste componenti di frequenza è troppo bassa, essa può apparire dopo la digitalizzazione come una frequenza diversa, che nel segnale originale non era affatto presente.

Questo effetto lo abbiamo già conosciuto con il teorema di campionamento.
</note>

--- style="font-size: smaller;"

## Filtro anti-aliasing

[picture:1131:a_adc_dac_filter_aa:Conversione A/D e D/A con filtro anti-aliasing e filtro di ricostruzione]

* Il filtro si trova *prima* del convertitore A/D
* Limita la banda di frequenza del segnale di ingresso
* Possono essere utilizzati filtri passa-basso o passa-banda
* Le componenti di frequenza critiche devono essere sufficientemente soppresse

<fragment>
In particolare, le frequenze superiori a $\frac{f_\mathrm{S}}{2}$ non devono raggiungere indisturbate il convertitore A/D.
</fragment>

<note>
Il filtro anti-aliasing impedisce che frequenze per cui la frequenza di campionamento non è sufficientemente alta raggiungano il convertitore A/D.

A seconda dell'applicazione, può essere utilizzato ad esempio un filtro passa-basso o passa-banda. Per segnali vocali può essere ad esempio sensato un filtro passa-banda.

È decisivo che le componenti di frequenza che potrebbero portare ad aliasing vengano sufficientemente soppresse prima della digitalizzazione.
</note>

---

[question:AF622]

---

[question:AF623]

---
## Generatore di frequenza di campionamento

<left>
[picture:1132:a_anit_alias:Filtro anti-aliasing, convertitore A/D e generatore di clock]
</left>
<right>
* Il convertitore A/D necessita di un clock per il campionamento
* Il clock determina i punti temporali dei singoli campioni
* La sua frequenza determina la frequenza di campionamento
* La frequenza del clock può essere fissa o controllabile
</right>

<note>
Il generatore di frequenza di campionamento stabilisce quando il convertitore A/D acquisisce un nuovo campione.

La sua frequenza determina quindi direttamente la frequenza di campionamento. La frequenza del clock può essere prefissata o, ad esempio, controllata da un microcontrollore.
</note>

---

[question:AF620]

---

## Ritorno al segnale analogico

* Il convertitore D/A genera dai campioni digitali nuovamente valori di tensione analogici
* I valori vengono emessi a intervalli temporali fissi
* All'uscita si forma inizialmente un andamento del segnale non idealmente liscio
* Transizioni nette contengono componenti di alta frequenza

<note>
Sul lato di uscita avviene il processo inverso.

Il convertitore D/A emette i singoli valori digitali come valori di tensione analogici. A causa dell'emissione a tempo discreto, inizialmente non si forma un andamento idealmente liscio.

In particolare, bordi e transizioni netti contengono ulteriori componenti di segnale ad alta frequenza.
</note>

--- style="font-size: smaller;"

## Filtro di ricostruzione

<left>
[picture:300:a_adc_4bit:Segnale prima del filtro di ricostruzione]
</left>
<right>
[picture:299:a_adc_12bit:Segnale dopo il filtro di ricostruzione]
</right>

* Il filtro di ricostruzione si trova *dopo* il convertitore D/A
* Lascia passare la banda di frequenza utile desiderata
* Le componenti di segnale ad alta frequenza indesiderate vengono soppresse
* Possono essere utilizzati filtri passa-basso o passa-banda

<fragment>
In questo modo si ottiene nuovamente un segnale di uscita analogico il più pulito possibile.
</fragment>

<note>
Il filtro di ricostruzione rimuove le componenti di segnale ad alta frequenza indesiderate all'uscita del convertitore D/A.

A sinistra è rappresentato un segnale prima della filtrazione. I bordi chiaramente visibili contengono componenti di alta frequenza.

Dopo la filtrazione si forma un andamento del segnale più liscio, che si avvicina di più al segnale analogico desiderato.

A seconda dell'applicazione, può essere utilizzato ad esempio un filtro passa-basso o passa-banda.
</note>

---

[question:AF624]

---

[question:AF625]