Come abbiamo già imparato, le batterie forniscono una tensione elettrica perché al loro interno le cariche vengono separate. Ciò è ottenuto attraverso processi elettrochimici. Questi hanno luogo non appena il circuito è chiuso. Gli accumulatori, chiamati in breve accumulatori, funzionano in modo molto simile. Tuttavia, hanno la particolarità di essere ricaricabili. In questo caso, viene applicata una tensione all'accumulatore e la reazione elettrochimica procede in senso inverso. Successivamente, la scarica può ricominciare. Le batterie, invece, non possono essere ricaricate, ma sono utilizzabili solo una volta.

Nei ricetrasmettitori portatili vengono solitamente utilizzati accumulatori, ma a volte anche batterie. Per far funzionare le stazioni radio indipendentemente dalla rete elettrica, ad esempio durante un fieldday, vengono spesso utilizzati accumulatori.

La stampa sulle batterie (figura [ref:n_Bat_AA]) indica, ad esempio, il polo positivo e negativo e richiama l'attenzione sull'uso con la polarità corretta. Per le batterie, l'avviso di sicurezza «Non ricaricabile» deve essere sempre osservato.

La figura [ref:n_schaltzeichen_batt] mostra il simbolo di circuito di una batteria o di un accumulatore. La linea lunga nel simbolo di circuito indica il polo positivo, quella corta il polo negativo. Come regola mnemonica vale: un segno più richiede 2 linee, un segno meno solo una.

[question:NB201]
[question:NB203]

<margin>
[photo:89:n_Bat_AA:Una batteria con indicazione dei poli e avvertenze di sicurezza]
</margin>

<margin>
[picture:517:n_schaltzeichen_batt:Simbolo di circuito di una batteria]
</margin>

<webindepth>
Esistono batterie e accumulatori molto diversi con tensioni, capacità e forme diverse:
* Indicazioni di tensione comuni per batterie o accumulatori sono ad esempio $\qty{1,5}{\volt}$ o $\qty{9}{\volt}$. Ma esistono anche con altre tensioni. Le automobili radiocomandate, ad esempio, utilizzano solitamente $\qty{7,2}{\volt}$. Negli utensili alimentati a batteria si trovano spesso accumulatori da $\qty{18}{\volt}$, $\qty{20}{\volt}$ o $\qty{40}{\volt}$.
* La capacità di una batteria o di un accumulatore è indicata in amperora ($\unit{\ampere\hour}$). Se un accumulatore ha una capacità di $\qty{5}{\ampere\hour}$, può far fluire una corrente di un ampere per 5 ore - o, ad esempio, anche una corrente di 0,5 ampere per 10 ore o una corrente di $\qty{5}{\ampere}$ per solo un'ora. Per le batterie, spesso manca l'indicazione della capacità. Le batterie domestiche comuni hanno spesso una capacità inferiore a $\qty{5}{\ampere\hour}$. Gli accumulatori grandi possono avere anche $\qty{100}{\ampere\hour}$ o più di capacità. Per gli accumulatori, a differenza delle batterie, la capacità è praticamente sempre indicata.
* Per quanto riguarda le forme, le celle cilindriche AA e AAA sono molto conosciute e utilizzate nella maggior parte degli elettrodomestici. Ma soprattutto per gli accumulatori esistono tutte le forme possibili. Spesso anche forme che si adattano a un solo apparecchio.
</webindepth>

<margin>
[photo:209:batterien_und_akkus_sammlung:Varie batterie e accumulatori]
</margin>

<attention>
Gli accumulatori non dovrebbero mai essere completamente scaricati. Questa cosiddetta scarica profonda può danneggiare l'accumulatore. Praticamente, la scarica può essere riconosciuta dal fatto che la tensione dell'accumulatore diminuisce gradualmente. Il prelievo di corrente deve essere interrotto prima che si scenda al di sotto della tensione minima specificata dal produttore.
</attention>

Molti apparecchi necessitano di più batterie. Di solito, ciò serve ad aumentare la tensione quando la tensione di una singola batteria, ad esempio di $\qty{1,5}{\volt}$, non è sufficiente per il funzionamento. Nel vano batterie dell'apparecchio, queste sono collegate in serie, in modo che il polo negativo della batteria precedente incontri rispettivamente il polo positivo di quella successiva. La tensione agli estremi di questa catena si calcola come segue:

$\text{tensione totale} = \text{Numero di batterie} \cdot \text{Tensione della batteria}$

[question:NB204]

---

In generale, per le batterie e gli accumulatori si dovrebbe evitare un cortocircuito. Soprattutto con accumulatori moderni e potenti, esiste il rischio di surriscaldamento. Questi possono prendere fuoco o, a causa della corrente di cortocircuito che si genera, causare un incendio.

<danger>
Mentre negli alimentatori un fusibile può interrompere il flusso di corrente in caso di guasto, questo meccanismo di protezione manca spesso nelle batterie o negli accumulatori. L'intensità di corrente che le batterie e gli accumulatori possono fornire supera spesso di molte volte la corrente massima degli alimentatori. Ciò vale in particolare per accumulatori ad alta capacità come le batterie per auto, che possono fornire brevemente $\qty{1000}{\ampere}$ e più corrente. Quando si utilizzano accumulatori esterni ad alta capacità, deve essere assolutamente previsto un fusibile aggiuntivo, come mostrato ad esempio nella figura [ref:n_Bat_Sicherung]!
[photo:90:n_Bat_Sicherung:Scatola di connessione con fusibili per auto (fusibili a lama) e uscite protette da inversione di polarità per la protezione di accumulatori potenti]
</danger>

[question:ND110]

Per gli accumulatori vengono utilizzate tecnologie molto diverse, basate su diverse reazioni elettrochimiche: da molti decenni vengono utilizzate batterie al piombo nelle auto. I piccoli dispositivi portatili utilizzavano in passato accumulatori al nichel e cadmio (NiCd) e successivamente la tecnologia al nichel-metallo idruro (NiMH). Nei telefoni cellulari, nelle fotocamere digitali o nei notebook oggi dominano gli accumulatori con tecnologia agli ioni di litio. Nel radioamatoriale vengono sempre più utilizzati anche accumulatori al litio-ferro-fosfato (LiFePO$_4$).

Le differenze nelle reazioni elettrochimiche devono essere considerate durante la ricarica di questi diversi tipi di accumulatori. Devono essere utilizzati caricabatterie specificamente adattati alla tecnologia. Procedure di carica e scarica improprie possono portare al surriscaldamento degli accumulatori. Al contatto, ciò può causare pericolose ustioni. Sono possibili anche esplosioni degli accumulatori e incendi a causa del surriscaldamento. A causa dei liquidi rilasciati, possono verificarsi ustioni chimiche o avvelenamenti.

<attention>
Le batterie e gli accumulatori devono sempre essere smaltiti correttamente. Non appartengono ai rifiuti domestici! Ciò è indicato dal simbolo del bidone della spazzatura barrato (confronta figura [ref:n_Bat_AA]). In Svizzera, tutti i punti vendita ritirano gratuitamente batterie e accumulatori.
</attention>

[question:NK306]

<latexonly>
\newpage
</latexonly>
