La potenza di trasmissione generata dal trasmettitore dovrebbe essere irradiata dall'antenna nel modo più completo possibile e senza perdite. Per questo motivo sono necessari cavi per antenna speciali, chiamati in linguaggio tecnico linee di trasmissione.

<margin>
[photo:65:n_Koax_Detail:Dettaglio di un cavo coassiale]
</margin>

Il più diffuso è il *cavo coassiale* (figura [ref:n_Koax_Detail]). Nel linguaggio comune si parla spesso in modo abbreviato di cavi coassiali. I cavi coassiali sono costituiti ciascuno da un conduttore interno e uno esterno isolati l'uno dall'altro. Il conduttore esterno circonda quello interno in forma tubolare, all'esterno il cavo è ricoperto da una guaina protettiva. Esistono cavi coassiali nelle più svariate versioni:
* spessi o sottili
* con conduttore interno flessibile o rigido
* con conduttori esterni in treccia di filo e/o lamina o addirittura in tubo di rame massiccio

% Dopo ticket #20292449 temporaneamente rimosso
%<margin>
%L'*attenuazione* può essere illustrata con il getto d'acqua di un tubo da giardino: se il tubo è %corto, all'estremità esce un getto d'acqua forte. Se invece il tubo è molto lungo, il getto d'acqua %che esce è debole.
%</margin>

<margin>
[photo:66:n_Koaxialkabel:Esempi di cavi coassiali comuni]
</margin>

Ma anche nel miglior cavo coassiale si verifica una perdita, perché una parte della potenza di trasmissione viene convertita in calore. Quanto siano elevate le perdite di una linea di trasmissione è indicato dalla cosiddetta *attenuazione del cavo*, che nelle schede tecniche è solitamente espressa in decibel ($\unit{\dB}$) per $\qty{100}{\meter}$. Più lungo è un cavo coassiale, maggiore è la perdita dovuta all'attenuazione. Anche la frequenza dell'oscillazione elettrica gioca un ruolo: all'aumentare della frequenza aumenta l'attenuazione del cavo.

[question:NG207]

Un'altra caratteristica importante delle linee di trasmissione è la cosiddetta *impedenza caratteristica*, espressa in ohm ($\unit{\ohm}$). Si tratta di una proprietà che dipende dalla struttura della linea, tra l'altro dalla distanza tra conduttore interno ed esterno. La lunghezza della linea non ha alcun effetto sull'impedenza caratteristica.

Se si collegano linee di trasmissione con diversa impedenza caratteristica, nel punto di connessione si verificano indesiderate riflessioni di oscillazioni ad alta frequenza. Di conseguenza, una parte della potenza di trasmissione viene riflessa verso il trasmettitore e quindi non può essere irradiata. Nel peggiore dei casi, la potenza riflessa può addirittura danneggiare il trasmettitore.

Il connettore per antenna dei dispositivi radioamatoriali è quasi sempre progettato per un'impedenza caratteristica di $\qty{50}{\ohm}$. Di conseguenza, i cavi coassiali comuni in radioamatoriale hanno un'impedenza caratteristica di $\qty{50}{\ohm}$. Nella tecnica televisiva sono comuni anche cavi coassiali con un'impedenza caratteristica di $\qty{75}{\ohm}$. Più raramente si trovano cavi coassiali con $\qty{60}{\ohm}$.

[question:NG201]
