Nella sezione [sec:stoerungen_elektronischer_geraete_1] abbiamo già conosciuto i tipici *disturbi* dei dispositivi e degli impianti elettronici – ad esempio dovuti all'irradiazione diretta nel contenitore o all'accoppiamento nei cavi di alimentazione – nonché le opportune contromisure e comportamenti. In questa sezione approfondiremo ulteriormente questi aspetti.

[question:AJ105]

Se nei ricevitori autocostruiti digitali si verificano disturbi di ricezione, una possibile causa potrebbe essere una schermatura insufficiente del *ricevitore*. In questo caso è consigliabile montare il circuito stampato del *ricevitore* in un contenitore metallico collegato a terra. Soprattutto nei ricevitori SDR o nelle soluzioni autocostruite basate sulla tecnologia SDR, una buona schermatura è assolutamente necessaria per evitare interferenze. Viceversa, si riducono anche le emissioni indesiderate da parte di questi dispositivi.

[question:AJ103]

---

Nella sezione [sec:stoerungen_elektronischer_geraete_1] abbiamo già trattato l'accoppiamento nelle linee di rete. Tuttavia, esiste un'altra contromisura che esamineremo più in dettaglio di seguito. Se i *disturbi* penetrano attraverso il cavo di alimentazione, è consigliabile installare un *filtro di rete* sotto forma di un *filtro passa-basso* (cfr. figura [ref:a_netzfilter] e figura [ref:a_netzfilter_draw]). Questi *filtri* sono disponibili come dispositivi già pronti, nel rispetto delle normative VDE.

[question:AJ116]
[question:AJ117]
[question:AJ118]

<margin>
[photo:244:a_netzfilter:Filtro di rete]
[picture:367:a_netzfilter_draw:Circuito di un filtro di rete]
</margin>

Diverse tecniche di trasmissione, a causa delle loro caratteristiche di modulazione, hanno effetti diversi sui *disturbi* di dispositivi e cavi. In particolare, i tipi di modulazione CW e SSB (in cui l'*ampiezza* cambia rapidamente) spesso causano interferenze nei cavi degli altoparlanti e una conseguente rettifica dell'*alta frequenza* nelle giunzioni base-emettitore nella parte BF degli amplificatori. La giunzione base-emettitore si comporta qui come un *diodo* e raddrizza l'*alta frequenza*. Ciò rende udibile la BF demodulata negli altoparlanti.

[question:AJ107]
[question:AJ106]

Per proteggere un ricevitore DAB+ ($\qtyrange{174}{230}{\mega\hertz}$) dal forte *segnale* di un trasmettitore vicino in banda dei $\qty{2}{\metro}$, nella linea di alimentazione dell'*antenna* dovrebbe essere installato un *filtro passa-alto*. Tuttavia, ciò è efficace solo con antenne riceventi passive. In particolare, i preamplificatori d'antenna non selettivi vengono rapidamente *sovramodulati* dai *segnali* di trasmissione vicini, poiché amplificano un'ampia *banda di frequenza*.
Con le antenne riceventi attive, un *filtro passa-alto* deve essere installato prima del preamplificatore d'antenna.
Quando si installano *filtri*, occorre considerare anche l'attenuazione di inserzione dei *filtri* nella banda passante, ad esempio per un *filtro passa-alto* per un cavo televisivo satellitare. Questa dovrebbe essere il più bassa possibile e non superare $\qtyrange{2}{3}{\dB}$ per permettere al *segnale ricevuto* desiderato di passare il più liberamente possibile.

[question:AJ114]
[question:AJ108]

In generale, ha senso installare dietro un potente trasmettitore in onde corte un *filtro passa-basso* con una *frequenza di taglio* di $\qtyrange{30}{40}{\mega\hertz}$. Anche utilizzando un accordatore d'antenna in configurazione *filtro passa-basso* (filtro Pi o LC) si può ottenere un effetto passa-basso che sopprime efficacemente le *emissioni di armoniche*.

[question:AJ112]
[question:AJ104]

Forti *segnali* di trasmissione di una stazione radioamatoriale possono causare nei ricevitori DAB+, TV e FM disturbi di ricezione, *rumori parassiti* o interruzioni/artefatti/silenzi (specialmente nei ricevitori digitali come DAB+). Questi *disturbi* sono spesso causati dalla *sovraeccitazione* dell'ingresso del *ricevitore* dovuta ad alte intensità di *segnale* nel luogo di ricezione e portano a una *riduzione* della *sensibilità* del *ricevitore* o alla *sovraeccitazione* dello stadio d'ingresso del *ricevitore*.

[question:AJ110]
[question:AJ111]
[question:AJ109]

Per evitare i problemi sopra menzionati, il radioamatore dovrebbe quindi operare sempre solo con la *potenza di trasmissione* minima necessaria per una comunicazione soddisfacente.

[question:AJ101]

Per *disaccoppiare* i disturbi in *alta frequenza* nei *circuiti* e nei dispositivi, vengono spesso utilizzati *condensatori* di blocco. Questi devono avere la proprietà di deviare l'*alta frequenza* verso *massa* nel modo più efficiente possibile. A questo scopo, i *condensatori* in ceramica sono particolarmente adatti. Sono inadatti i *condensatori* elettrolitici e a film plastico, poiché a causa della loro *struttura* avvolta possiedono un'alta *induttanza* parassita. Nei *condensatori* al tantalio, spesso viene collegato in parallelo un *condensatore* in ceramica a causa delle migliori proprietà di deviazione dell'*alta frequenza*, poiché da soli sono adatti solo per frequenze *alta frequenza* medie fino a circa $\qty{30}{\mega\hertz}$ e i *condensatori* in ceramica possono bloccare frequenze molto più elevate.
Per deviare efficacemente i disturbi in *alta frequenza*, deve essere presente una messa a terra efficace con bassa *impedenza*.

[question:AJ119]
[question:AJ102]

Nei cavi di *alimentazione elettrica* degli stadi in *alta frequenza* vengono spesso utilizzati induttori per *alta frequenza*. Questi rappresentano un'impedenza longitudinale per l'*alta frequenza* e bloccano efficacemente le *correnti entranti* ad *alta frequenza* negli stadi, nonché i riflussi di *alta frequenza* nell'*alimentazione elettrica* degli stadi.
A causa della loro *struttura* avvolta, questi induttori hanno anche capacità parassite, così che insieme alla loro *induttanza* formano punti di risonanza indesiderati (*circuiti oscillanti*). Ciò può portare a *risonanze parassite* indesiderate negli stadi in *alta frequenza*, causate dalle *risonanze parassite* degli induttori in *alta frequenza*. Le risonanze parassite possono influenzare negativamente le caratteristiche degli stadi in *alta frequenza*. Ciò può portare a effetti di retroazione indesiderati, specialmente negli amplificatori, nonché a cali nelle caratteristiche di potenza degli stadi in *alta frequenza*.

[question:AJ214]