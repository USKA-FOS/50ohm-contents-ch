L'alimentazione di un'antenna avviene sempre con una tensione e una corrente, che stanno tra loro in un rapporto specifico. Questo rapporto è chiamato impedenza di alimentazione.

Affinché possa essere erogata potenza, devono essere sempre presenti sia tensione *sia* corrente, poiché la potenza risulta dalla moltiplicazione di tensione e corrente. Se la tensione o la corrente fossero zero, non ci sarebbe né erogazione né assorbimento di potenza.

Tuttavia, per alcune antenne parliamo di antenne *alimentate in corrente* e per altre di antenne *alimentate in tensione*. Ciò significa che in alcune antenne, nel punto di alimentazione, è presente un'elevata corrente con una tensione relativamente bassa, oppure un'elevata tensione con una corrente relativamente bassa.


---

In un dipolo a semionda, l'impedenza di alimentazione dipende da dove avviene l'alimentazione. Ciò è dovuto al fatto che nel dipolo le cariche oscillano avanti e indietro, e al centro vengono mosse particolarmente molte cariche, cosa che chiamiamo ventre di corrente, mentre alle estremità si generano tensioni particolarmente elevate, cosa che chiamiamo ventre di tensione. Dove non vengono mosse cariche parliamo di nodo di corrente, e dove la tensione è zero parliamo di nodo di tensione. La figura [ref:e_strom_spannung_speisung_dipol] mostra la distribuzione di corrente e tensione sul dipolo.

[question:EG203]

<margin>
[picture:787:e_strom_spannung_speisung_dipol:Dipolo a semionda con distribuzione di tensione e corrente]
</margin>

---

Se alimentiamo quindi un dipolo a semionda al centro, devono essere mosse molte cariche e parliamo di un'antenna alimentata in corrente (bassa impedenza di alimentazione). Un dipolo a semionda alimentato all'estremità, invece, è un'antenna alimentata in tensione (alta impedenza di alimentazione). Per l'alimentazione all'estremità, come mostrato nella figura [ref:e_strom_spannung_speisung_dipol_ende], è necessario un adattatore. Ne parleremo più in dettaglio solo nella parte HB9.

<margin>
[picture:851:e_strom_spannung_speisung_dipol_ende:Dipolo a semionda alimentato all'estremità]
</margin>

---

Le antenne alimentate in corrente presentano quindi una bassa resistenza e quelle alimentate in tensione un'alta resistenza.

Ciò può essere ben illustrato utilizzando la legge di Ohm:

$ R = \frac{U}{I} $

Se si alimenta un dipolo al centro, lì è presente una tensione relativamente bassa con una corrente elevata. Il quoziente tra tensione e corrente è quindi piccolo, e la resistenza risultante è corrispondentemente bassa. Se invece l'alimentazione avviene all'estremità del dipolo, lì è presente un'alta tensione, mentre la corrente tende a zero. Di conseguenza, il quoziente diventa molto grande e la resistenza risultante assume valori corrispondentemente elevati.

Per le basse resistenze parliamo anche di comportamento *a bassa impedenza* ($\downarrow\unit{\ohm}$) e per le alte resistenze corrispondentemente di comportamento *ad alta impedenza* ($\uparrow\unit{\ohm}$).

<indepth>
Un ordine di grandezza tipico per l'*impedenza di alimentazione* di un'antenna alimentata in corrente è ad esempio da $\qty{36}{\ohm}$ a $\qty{100}{\ohm}$, e per le antenne alimentate in tensione da $\qty{1500}{\ohm}$ a $\qty{4000}{\ohm}$.
</indepth>

---

<indepth>
La distribuzione di corrente su un dipolo dipende dalla frequenza con cui l'antenna è operata. La figura [ref:e_stromverteilungen] mostra la distribuzione di corrente per multipli interi della frequenza fondamentale $f$ in un dipolo alimentato al centro. Si può vedere che per multipli pari della frequenza fondamentale si forma un nodo di corrente nel punto di alimentazione. In questo caso, la corrente lì è molto piccola, mentre la tensione è alta, e l'antenna appare ad alta impedenza nel punto di alimentazione. Per questo motivo, un dipolo alimentato al centro è risonante solo per multipli interi dispari della frequenza fondamentale. L'utilizzo di più bande può essere ottenuto spostando il punto di alimentazione, ad esempio su uno dei ventri di corrente come nella figura [ref:e_stromverteilungen]b (ad esempio nell'antenna Windom) o all'estremità dell'antenna (ad esempio antenna EFHW o Fuchs). In questi casi, tuttavia, sono necessari dispositivi di adattamento, sui quali entreremo nel dettaglio solo nella parte HB9.
  
[picture:1050:e_stromverteilungen:Distribuzioni di corrente a diverse frequenze fondamentali]
</indepth>

[question:EG204]
[question:EG205]
[question:EG206]
