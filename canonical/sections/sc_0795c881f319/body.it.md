% TODO: Quando arriverà il catalogo delle domande 4, qui alcune domande spariranno!

La resistenza elettrica l'abbiamo già conosciuta in relazione alla legge di Ohm. Le resistenze possono essere realizzate con materiali diversi. Per questo motivo si distinguono diversi materiali per resistenze, ad esempio:

- Resistenze a filo
- Resistenze a strato di carbone
- Resistenze a strato metallico
- Resistenze a strato di ossido metallico
- ...

<margin>
| l: Resistenza | X: Proprietà |
| Resistenze a filo | Resistenze per alte potenze per basse frequenze |
| Resistenze a strato metallico | Tolleranze di fabbricazione ridotte e dipendenza dalla temperatura basse, resistenze di precisione |
| Resistenze a strato di ossido metallico | Per frequenze superiori a $\qty{30}{\mega\hertz}$ |
[table:e_eigenschaften_widerstaende:Panoramica delle proprietà]
</margin>

Di seguito esamineremo questi materiali più in dettaglio - un riepilogo è nella tabella [ref:e_eigenschaften_widerstaende].

Le *resistenze a filo* sono tra le forme più antiche di resistenze elettriche. A causa delle loro proprietà vantaggiose – come l'elevata capacità di sovraccarico e il basso coefficiente di temperatura – vengono ancora utilizzate oggi. Spesso vengono anche chiamate resistenze avvolte, poiché un filo resistivo isolato con vernice, ad esempio in manganina o costantana, viene avvolto su un supporto ceramico. Tuttavia, un semplice filo resistivo avvolto agisce sempre anche come una bobina e possiede quindi un'induttanza relativamente elevata. Tratteremo le bobine più in dettaglio in un capitolo successivo; anticipiamo però che ciò rende l'impedenza della resistenza dipendente dalla frequenza. Nella tecnica radiofonica questo comportamento è generalmente indesiderato. Pertanto, le resistenze a filo sono particolarmente adatte come resistenze per alte potenze per corrente continua o per applicazioni a basse frequenze.

%EC101 Alta potenza bassa frequenza -> Resistenza a filo
[question:EC101]

Nelle resistenze a strato di carbone, il materiale resistivo è un sottile strato di carbone depositato sotto vuoto su un supporto. Le resistenze a strato di carbone sono economiche, ma presentano una tolleranza di fabbricazione relativamente ampia.

Nelle *resistenze a strato di ossido metallico* il materiale resistivo viene applicato sotto forma di un sottile strato su un materiale di supporto. Questo tipo di resistenza è largamente privo di induttanza e presenta una buona stabilità termica, quindi è particolarmente adatto per l'impiego a frequenze più elevate superiori a $\qty{30}{\mega\hertz}$.

%EC103 bassa induttanza 30Mhz -> Ossido metallico
[question:EC103]

Le resistenze a *strato metallico* possono essere prodotte con alta precisione, cioè con una bassa tolleranza di fabbricazione. Sono adatte come resistenze di precisione. Sono indipendenti dalla temperatura, ma meno prive di induttanza.

%EC102 Resistenza di precisione > Resistenza a strato metallico
[question:EC102]


Le antenne artificiali, cioè i carichi fittizi, li conosceremo nella sezione [sec:dummy_load_1]. Per alte frequenze (ad es. VHF) si consiglia di costruire un carico fittizio preferibilmente con resistenze a strato di ossido metallico non avvolte. Per frequenze più basse (ad es. $\qty{50}{\mega\hertz}$ o $\qty{28}{\mega\hertz}$) si possono però utilizzare anche resistenze a strato di carbone. Decisivo è soprattutto che la resistenza non abbia spire, cioè non abbia induttanza propria e quindi non agisca come una bobina parassita, poiché tale induttanza renderebbe il valore della resistenza dipendente dalla frequenza – proprio questo è indesiderato in un carico fittizio. La resistenza dovrebbe essere sempre di circa $\qty{50}{\ohm}$, indipendentemente dalla frequenza. Pertanto *non* dovrebbero essere utilizzate resistenze a filo. Anche la capacità propria dovrebbe essere il più bassa possibile per questo motivo. Inoltre, le resistenze utilizzate devono essere sufficientemente resistenti alla temperatura, poiché convertono la potenza assorbita in calore.

%EC107 DL
[question:EC107]
%EC104 DL
[question:EC104]

Per risolvere le seguenti domande bisogna sapere che dieci resistenze collegate in parallelo da $\qty{500}{\ohm}$ ciascuna danno insieme una resistenza totale di $\qty{50}{\ohm}$. Su questa relazione torneremo più in dettaglio in un capitolo successivo, quando parleremo di collegamenti in serie e in parallelo delle resistenze.

%EC106
[question:EC106]
%EC105 DL
[question:EC105]
