Oltre ai ben noti accumulatori al piombo (Pb) e agli accumulatori al nichel-metallo idruro (NiMH), nella tecnica radio, ad esempio nell'uso portatile, ricorriamo sempre più agli accumulatori al litio-ferro-fosfato (LiFePO4). Diamo prima un'occhiata a un accumulatore e alle sue iscrizioni nella figura [ref:a_akku_lifepo4].

<margin>
[photo:175:a_akku_lifepo4:LiFePO4]
</margin>

<indepth>
* Capacità: $\qty{4200}{\milli\ampere\hour}$
* Tensione: 4S1P / $\qty{13,2}{\volt}$
% * Entladung: 30C Constant / 40C Burst
% * Balance Stecker: JST-XH
% * Entlastung Stecker: $\qty{5.5}{\milli\meter}$ Kugel-Stecker

I dati più importanti per noi sono la tensione nominale $\qty{13,2}{\volt}$ e la configurazione di collegamento 4S1P. Significa: 4 celle sono collegate in serie (4S), e c'è solo una di queste stringhe (1P). Di solito, le celle LiFePO4 hanno una tensione nominale di $\qty{3,2}{\volt}$ a $\qty{3,3}{\volt}$. Quindi risulta $\qty{3,3}{\volt} \cdot 4 = \qty{13,2}{\volt}$.

In un accumulatore 4S2P ci sono in totale 8 celle installate: 4 celle in serie ciascuna, e due di queste stringhe sono collegate in parallelo. Questo dà una tensione di $\qty{13,2}{\volt}$, ma una capacità di $\qty{8400}{\milli\ampere\hour}$.

</indepth>

Nell'accumulatore di esempio è indicata una capacità nominale di $\qty{4200}{\milli\ampere\hour}$. La capacità nominale dell'accumulatore $Q$ è anche chiamata carica ed è espressa in $\unit{\ampere\hour}$ o $\unit{\milli\ampere\hour}$.

Per il nostro accumulatore di esempio, ciò corrisponde a $\qty{4,2}{\ampere\hour}$. Teoricamente significherebbe che possiamo scaricare il nostro accumulatore per $\qty{1}{\hour}$ con $\qty{4,2}{\ampere}$ o per $\qty{2}{\hour}$ con $\qty{2,1}{\ampere}$ ecc. Questo è descritto dalla formula:

$t=\frac{Q}{I}$

$t=\frac{\qty{4,2}{\ampere\hour}}{\qty{4,2}{\ampere}} = \qty{1}{\hour}$

[question:AB210]

Ora vogliamo anche sapere quanta energia elettrica è immagazzinata nell'accumulatore. L'energia ($\unit{\watt\hour}$) è la carica $Q$ ($\unit{\ampere\hour}$) dell'accumulatore moltiplicata per la tensione totale $U$ in volt.

$\qty{1}{\watt\hour} = \qty{1}{\ampere\hour} \cdot \qty{1}{\volt}$

Per il nostro esempio calcoliamo $\qty{4,2}{\ampere\hour} \cdot \qty{13,2}{\volt} = \qty{55,44}{\watt\hour}$ come energia immagazzinata.

[question:AB501]

%Die Entladung dieses Akkus kann mit einem konstanten Entladestrom von "30 C" erfolgen. Das bedeutet, dass der Akku mit 30 $\cdot$ Kapazität $Q$ entladen werden kann.
%
%Entladestrom: $I = 30 \cdot \qty{4200}{\milli\ampere} = \qty{126}{\ampere}$
%
%Das ist allerdings nur ein theoretisch möglicher Wert, da unser Akku somit innerhalb von $\qty{120}{\second}$ entladen wäre. Auch der Kabelquerschnitt ist dabei zu berücksichtigen.
%

Nel collegamento in serie degli accumulatori, come nella figura [ref:a_akku_4S1P], le tensioni si sommano e la capacità rimane uguale.
Nel collegamento in parallelo, come nella figura [ref:a_akku_4S2P], la tensione rimane uguale e le capacità si sommano.

<margin>
% TODO Bild Reihenschaltung liegt bei DG1HXJ als .tex
[photo:176:a_akku_4S1P:collegamento in serie]
</margin>

<margin>
% TODO Bild Parallelschaltung liegt bei DG1HXJ als .tex
[photo:177:a_akku_4S2P:collegamento in parallelo]
</margin>

<attention>
Nota quando usi un accumulatore LiFePO4 configurato come 4S1P, che possono essere presenti tensioni da $\qty{10}{\volt}$ a $\qty{14,4}{\volt}$. Non tutti gli apparecchi radio possono funzionare con queste tensioni. È anche importante collegare solo celle/accumulatori con gli stessi dati, poiché le celle si influenzano a vicenda e potrebbero altrimenti danneggiarsi. Soprattutto con gli attuali accumulatori al litio, è utile installare un dispositivo di monitoraggio (bilanciatore, monitor della batteria). Questo garantisce, tra l'altro, il necessario bilanciamento delle tensioni delle celle e una carica ottimale.
</attention>

---


% In der Abb. [ref:a_akku_lifepo4_anschluss]
% TODO Bild Infobox Anschluss Akku liegt bei DG1HXJ als .tex
%<margin>
%[photo:178:a_akku_lifepo4_anschluss:LiFePO4 Anschlüsse]
%</margin>

Per risolvere la domanda seguente, bisogna sapere che la tensione totale corrisponde alla somma delle tensioni delle celle. La carica totale, invece, corrisponde alla carica di una cella.

[question:AB209]

Per la prossima domanda, bisogna prima determinare la quantità di carica estraibile del $\qty{90}{\percent}$.
Il tempo di scarica $t$ risulta da: $t=\frac{Q}{I}$

[question:AB211]
