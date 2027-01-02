Un oscilloscopio è un voltmetro in grado di visualizzare l'andamento temporale delle tensioni. Proprio come altri voltmetri, gli oscilloscopi hanno un'alta resistenza interna. Di solito è possibile misurare due o più tensioni contemporaneamente. L'apparecchio nella figura [ref:e_oszilloskop_digital], ad esempio, è impostato in modo che due segnali condividano lo schermo.

<margin>
[photo:212:e_oszilloskop_digital: Oscilloscopio con numerose funzioni aggiuntive]
</margin>

Osserviamo ora più da vicino la visualizzazione dell'oscilloscopio nella figura [ref:e_oszilloskop_bildschirmfoto_sinus]. Con un oscilloscopio è possibile determinare, ad esempio, i parametri caratteristici di una tensione alternata sinusoidale ($T$, $\hat{U}$, $U_\text{SS}$ e $U_\text{eff}$). Oltre all'andamento del segnale, vengono visualizzati un valore di tempo e uno di tensione – nell'esempio $\qty{50,0}{\nano\second}$ e $\qty{500}{\milli\volt}$. Ciò significa che un quadretto in direzione orizzontale corrisponde a 50 nanosecondi e in direzione verticale a 500 millivolt. Questi quadretti sono spesso chiamati divisioni o parti di scala, da cui anche la notazione $\qty{500}{\milli\volt\per\oszidiv}$.

<margin>
[photo:214:e_oszilloskop_bildschirmfoto_sinus:una tensione sinusoidale, visualizzata su un oscilloscopio digitale]
</margin>

---

Possiamo immaginarlo come un sistema di coordinate e leggere la durata del periodo ($T$) e l'ampiezza ($\hat{U}$). Nell'esempio, un periodo è lungo 5 quadretti o parti di scala. Moltiplicato per $\qty{50,0}{\nano\second}$ per parte di scala si ottiene la durata del periodo di $\qty{250,0}{\nano\second}$. L'ampiezza, cioè la massima deviazione dalla posizione zero, è di $\qty{1500}{\milli\volt}$ o $\qty{1,5}{\volt}$, poiché è alta 3 parti di scala e ogni parte corrisponde a $\qty{500}{\milli\volt}$.

[question:EI301]
[question:EI305]

<tip>
Per misurazioni semplici, molti oscilloscopi digitali hanno un tasto AUTO. Quando lo si preme, alcune impostazioni vengono eseguite automaticamente e di solito appare un'immagine stabile dei segnali applicati. La visualizzazione può essere spostata in orizzontale. Una manopola con questa funzione è spesso etichettata come X-Posizione. Per leggere la durata del periodo, si sposta un punto caratteristico come un passaggio per lo zero su una linea verticale della griglia e si conta quante parti di scala corrispondono a un periodo.
</tip>

---

Una volta nota la durata del periodo di un'oscillazione, è possibile determinarne anche la frequenza. Nella sezione [sec:amplitude_periode] abbiamo già appreso la relazione qualitativa: la frequenza indica il numero di oscillazioni al secondo. Se la durata del periodo è di un secondo, si ottiene una frequenza di $\qty{1}{\hertz}$. Se dimezziamo la durata del periodo a mezzo secondo, due oscillazioni rientrano in un secondo – la frequenza sarà quindi di $\qty{2}{\hertz}$.

Qui consideriamo ora questa relazione come formula:

$f=\dfrac{1}{T} \qquad \text{oppure} \qquad T=\dfrac{1}{f}$

La frequenza in hertz è il reciproco della durata del periodo in secondi.

Il segnale nella figura [ref:e_oszilloskop_bildschirmfoto_sinus] ha quindi la frequenza

$f = \dfrac{1}{\qty{250}{\nano\second}} = \qty{4}{\mega\hertz}$

[question:EB408]
[question:EB409]
[question:EB411]
[question:EB410]
[question:EI302]
[question:EI306]

---

A volte i segnali vengono deformati involontariamente. Ciò accade, ad esempio, quando viene immessa una tensione d'ingresso troppo alta in un amplificatore. Si dice allora che l'amplificatore è sovramodulato e il suo segnale di uscita è distorto. Distorsioni forti come nella figura [ref:e_oszilloskop_verzerrt] possono essere rilevate con un oscilloscopio. Per valutare i segnali audio nel campo radioamatoriale, questo di solito è sufficiente.

<margin>
[photo:215:e_oszilloskop_verzerrt:segnale d'ingresso sinusoidale (sopra) e segnale di uscita distorto di un amplificatore sovramodulato]
</margin>

<indepth>
Se un segnale ad alta frequenza è privo di distorsioni che influenzano altre bande di frequenza, non è possibile valutarlo abbastanza bene con un oscilloscopio. Per questo, un analizzatore di spettro è lo strumento di misura adatto.
</indepth>

% EI304 distorsioni BF
[question:EI304]
