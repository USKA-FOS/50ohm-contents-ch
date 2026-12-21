Abbiamo imparato che nella modulazione di ampiezza, oltre alla portante, si generano due bande laterali, una inferiore (LSB) e una superiore (USB), che contengono tutte le informazioni del segnale modulante, mentre la portante stessa non trasmette alcuna informazione. Poiché entrambe le bande laterali contengono le stesse informazioni, è sufficiente trasmetterne solo una e sopprimere la portante (cfr. figura [ref:e_ssb_einzelsignal]). Questo procedimento si chiama modulazione a banda laterale unica o Single Sideband (SSB). Il vantaggio dell'SSB consiste nel fatto che non si spreca potenza di trasmissione per la portante e per la seconda banda laterale, permettendo così di utilizzare tutta la potenza in modo efficiente per la trasmissione delle informazioni e, allo stesso tempo, la larghezza di banda necessaria è significativamente inferiore rispetto all'AM.


Nella modulazione a banda laterale unica (SSB), il segnale trasmesso contiene – a seconda della banda laterale selezionata sul trasmettitore-ricevitore – o la frequenza portante più la frequenza di modulazione BF (in USB) o la frequenza portante meno la frequenza di modulazione BF (in LSB). La figura [ref:e_ssb_einzelsignal] mostra due esempi: se si modula un trasmettitore con la frequenza portante di $\qty{7,100}{\mega\hertz}$ con un segnale BF di $\qty{1}{\kilo\hertz}$ in USB, il trasmettitore irradia una frequenza di $\qty{7,100}{\mega\hertz} + \qty{1}{\kilo\hertz} = \qty{7,101}{\mega\hertz}$. Se invece si modula il trasmettitore in LSB, il trasmettitore irradia una frequenza di $\qty{7,100}{\mega\hertz} -\qty{1}{\kilo\hertz} = \qty{7,099}{\mega\hertz}$.

<margin>
[picture:1056:e_ssb_einzelsignal:Bande laterali in AM e SSB]
</margin>

Le seguenti domande possono essere risolte secondo questo schema.

[question:EE203]
[question:EE204]

---

I segnali AM trasmettono entrambe le bande laterali e la portante e hanno quindi una larghezza di banda di poco più del doppio del segnale BF modulante (cfr. figura [ref:e_ssb_einzelsignal]). La larghezza di banda di un segnale SSB corrisponde approssimativamente alla larghezza di banda del segnale BF modulante (dopo la filtrazione e la limitazione della larghezza di banda del segnale BF). In SSB, anche le componenti del segnale al di sotto di $\qty{300}{\hertz}$ e la portante ($\qty{0}{\hertz}$) non vengono trasmesse e vengono soppresse. Pertanto, l'SSB ha poco meno della metà della larghezza di banda dell'AM.

<margin>
[picture:743:e_ssb_einzelsignal:Bande laterali in AM e SSB]
</margin>

[question:EE202]
[question:EE201]

---

Come abbiamo già imparato nella sezione [sec:morsetelegrafie] sul tema della telegrafia Morse con *Continuous Wave* (CW), in essa un'onda portante ad alta frequenza costante viene accesa e spenta secondo un determinato ritmo. I segnali CW richiedono, rispetto a segnali modulati vocalmente come AM e SSB, la minore larghezza di banda. Ciò è dovuto al fatto che in CW viene manipolata una sola frequenza e non, come nei segnali vocali, devono essere trasmesse simultaneamente più componenti di frequenza di un segnale BF.

<indepth>
La larghezza di banda dei segnali CW dipende dalla velocità di segnalazione (velocità di manipolazione) e, a velocità medie di trasmissione di 20 parole al minuto (100 caratteri al minuto), è di circa $\qty{300}{\hertz}$.
</indepth>

[question:EE207]

Per evitare interferenze con stazioni adiacenti nella banda di frequenza, la larghezza di banda occupata di un segnale SSB dovrebbe essere limitata a un massimo di circa $\qty{2,7}{\kilo\hertz}$. Questa larghezza di banda è completamente sufficiente per una buona intelligibilità del parlato. Per questo motivo, il segnale BF del microfono nel trasmettitore viene limitato in banda: le componenti di frequenza al di sotto di circa $\qty{300}{\hertz}$ e al di sopra di circa $\qty{3}{\kilo\hertz}$ vengono soppresse, poiché contribuiscono poco all'intelligibilità del parlato.

[question:EJ211]
[question:EJ210]

Nella pratica, i filtri SSB per la generazione di un segnale SSB hanno spesso una larghezza di banda di soli circa $\qty{2,4}{\kilo\hertz}$. Anche questa larghezza di banda inferiore è sufficiente in molti casi per una buona intelligibilità del parlato e consente allo stesso tempo un utilizzo ancora più efficiente dello spettro di frequenza disponibile.

[question:EF310]

Le interferenze con stazioni adiacenti possono anche verificarsi a causa dei cosiddetti *splatter*, che possono essere causati da un guadagno del microfono impostato troppo alto e quindi da una sovraeccitazione degli stadi BF. Nel segnale trasmesso, ciò si traduce in un aumento della larghezza di banda della trasmissione SSB, che può disturbare altre stazioni.

[question:EJ215]

Un guadagno del microfono troppo basso (ampiezza BF) porta a una minore modulazione del trasmettitore SSB, con conseguente riduzione della potenza d'uscita. Pertanto, è importante che il guadagno del microfono sia ottimizzato per una buona comunicazione in SSB (non troppo alto e non troppo basso). Nel capitolo sul compressore dinamico, lo approfondiremo ulteriormente.

[question:EE206]
[question:EE205]
