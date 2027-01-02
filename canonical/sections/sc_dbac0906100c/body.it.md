Come abbiamo già imparato nella sezione [sec:antennenformen_2], un dipolo a semionda può essere alimentato anche a un'estremità. L'impedenza di alimentazione per una lunghezza del filo di $\lambda / 2$ o multipli di essa è elevata (circa $\qtyrange{2000}{2500}{\ohm}$).

Per l'adattamento di un'antenna alimentata all'estremità esistono diverse possibilità. Di seguito consideriamo tre varianti tipiche:

* Circuito Fuchs
* Trasformatore per l'adattamento di impedenza
* Antenna Zeppelin

Una possibilità di adattamento è il circuito Fuchs già discusso (cfr. figura [ref:a_fuchskreis]). Si tratta di un circuito risonante parallelo sintonizzato sulla frequenza operativa. Trasforma la bassa impedenza della linea di alimentazione sull'alta impedenza di alimentazione dell'antenna a semionda alimentata all'estremità e compensa allo stesso tempo eventuali componenti reattive presenti.

<margin>
[picture:310:a_fuchskreis:Circuito Fuchs per l'adattamento di un'antenna a semionda alimentata all'estremità]
</margin>

[question:AG419]

---

Un'altra possibilità è un trasformatore (cfr. figura [ref:a_unun_1_49]) con un rapporto di trasformazione di $r = 1:7$. Poiché sia la tensione che la corrente vengono moltiplicate o divise per il fattore $\num{7}$, si ottiene per la resistenza una trasformazione di $1:7^2 = 1:49$ corrispondente a $(1 \cdot \qty{50}{\ohm}) : (49 \cdot \qty{50}{\ohm}) = \qty{50}{\ohm} : \qty{2450}{\ohm}$.

<margin>
[photo:332:a_unun_1_49:Un-Un 1 a 49 per l'adattamento di un'antenna a semionda alimentata all'estremità]
[picture:315:a_endspeisung_1:Dipolo a semionda alimentato all'estremità con pigtail]
[picture:260:a_endspeisung_2:Dipolo a semionda alimentato all'estremità con cavo coassiale come contrappeso]
</margin>

<attention>
Per quanto riguarda la *trasformazione di impedenza* (trasformazione della resistenza), il rapporto spire di un trasformatore entra in gioco al quadrato, cioè un trasformatore con un rapporto spire di 1:7 fornisce una trasformazione di impedenza di 1:49. Per i balun e gli un-un spesso non è indicato se si tratta del rapporto spire o del rapporto di impedenza. Esiste quindi la possibilità di confusione. È comune indicare il rapporto di impedenza. Per un trasformatore con un rapporto spire ($r$) di 1:7 si parla ad esempio di un un-un 1:49.
</attention>

Come contrappeso si usa spesso un breve tratto di filo (almeno un ventesimo della lunghezza d’onda), cfr. figura [ref:a_endspeisung_1], o una parte della linea coassiale di alimentazione (almeno $\qty{0.05}{\lambda}$), cfr. figura [ref:a_endspeisung_2]. Un'induttanza di modo comune (abbreviazione MWS) impedisce che il resto del cavo di alimentazione diventi parte dell'antenna.

[question:AG123]
[question:AG124]

---

Invece di un circuito Fuchs o di un trasformatore si può utilizzare anche una linea bifilare di lunghezza $\lambda / 4$. In questo caso si parla di *antenna Zeppelin* (cfr. figura [ref:a_zeppelinantenne]). Come una linea trasforma un'impedanza lo esamineremo più in dettaglio in una sezione successiva.

La denominazione risale all'impiego di queste antenne sui dirigibili. Grazie alla linea bifilare lunga $\lambda / 4$, l'alta tensione si presenta solo alla sua estremità e quindi lontano dal dirigibile riempito di gas (cfr. figura [ref:a_zeppelinantenne_foto]).

<margin>
[picture:314:a_zeppelinantenne:Struttura di un'antenna Zeppelin]
[photo:336:a_zeppelinantenne_foto:Antenna Zeppelin (immagine simbolica)]
</margin>

[question:AG120]

---

Così come per un dipolo a semionda alimentato all'estremità, anche per altre forme di antenna si può utilizzare una linea di alimentazione con impedenza caratteristica diversa per l'adattamento. Nella sezione [sec:antennenformen_2] abbiamo già conosciuto le antenne a loop a onda intera; tra queste anche la Delta-Loop e l'antenna Quad. Un'antenna Delta-Loop (cfr. figura [ref:a_delta_loop]) ha, con bracci di uguale lunghezza, un'impedenza di alimentazione di circa $\qty{100}{\ohm}$. Inserendo una linea di $\lambda / 4$ con un'impedenza caratteristica di $\qty{75}{\ohm}$ si ottiene una trasformazione sui $\qty{50}{\ohm}$ usuali in radioamatoriale.

<margin>
[picture:311:a_delta_loop:Antenna Delta-Loop]
</margin>

[question:AG117]

<indepth>
Il valore ottimale per l'impedenza caratteristica di una linea di alimentazione $\lambda / 4$ utilizzata per l'adattamento si calcola dalla *media geometrica* delle due impedenze, ad esempio $\qty{50}{\ohm}$ e $\qty{100}{\ohm}$ corrispondente a $\sqrt{\qty{50}{\ohm} \cdot \qty{100}{\ohm}} \approx \qty{70,7}{\ohm}$.
</indepth>

Se si realizza il loop a onda intera come quadrato, allora la lunghezza di ogni lato deve corrispondere a un quarto della lunghezza d’onda.

[question:AG119]

<attention>
Come per il dipolo, la lunghezza meccanica di un'antenna a loop a onda intera differisce dalla lunghezza elettrica. A differenza del fattore di velocità per i dipoli, per i loop a onda intera esiste invece sorprendentemente un *fattore di allungamento*, cioè l'antenna deve essere qualche percento più lunga di quanto sarebbe una lunghezza d’onda nello spazio libero.
</attention>

---

Poiché le bande di frequenza presentano condizioni di propagazione diverse in diversi momenti del giorno, dell'anno e del ciclo solare, i radioamatori desiderano poter operare sul maggior numero possibile di bande di frequenza. Due esempi di antenne multibanda sono l'*antenna G5RV con due bracci di uguale lunghezza* (cfr. figura [ref:a_g5rv]) e una linea bifilare, e l'*antenna Windom alimentata asimmetricamente* (cfr. figura [ref:a_windom]), in cui grazie a dimensioni intelligenti si ottengono molte risonanze e quindi un utilizzo sul maggior numero possibile di bande radioamatoriali.

<margin>
[picture:313:a_g5rv:Antenna G5RV]
[picture:309:a_windom:Antenna Windom]
</margin>

[question:AG121]
[question:AG122]

---

Il fatto che un'antenna sia risonante non significa ancora che abbia anche una buona caratteristica di irradiazione. Spesso si desidera ottenere un'irradiazione il più possibile piatta. Per le antenne verticali eccitate rispetto a terra, una lunghezza di circa $5/8 \lambda$ rappresenta l'ottimo.

<indepth>
Un semplice filo con terra come polo opposto non è risonante a una lunghezza di $5/8 \lambda$. Le risonanze si ottengono solo a $1/4$, $3/4$, $5/4$, ecc. Pertanto è necessario un adattamento. Questo viene generalmente ottenuto inserendo una bobina che allunga la lunghezza elettrica da $5/8$ a $6/8$ (cioè $3/4$). Tali bobine si vedono spesso sulle antenne per veicoli a motore (cfr. figura [ref:a_fahrzeugantennen]).

[photo:1013:a_fahrzeugantennen:Antenne per veicoli con bobine]
</indepth>

<attention>
L'ottimo di $5/8 \lambda$ vale solo per antenne eccitate rispetto a terra. Se si considerano ad esempio dipoli alimentati al centro, che si trovano nello spazio libero o verticalmente, appena sopra il suolo, allora l'ottimo è a $5/4 \lambda$. Nella domanda seguente si intende un'antenna verticale eccitata rispetto a terra.
</attention>

[question:AG223]
