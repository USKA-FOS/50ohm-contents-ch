Innanzitutto consideriamo la resistenza d'ingresso del circuito. Nel settore radioamatoriale, questa dovrebbe essere esattamente $\qty{50}{\ohm}$. Quindi questa parte del calcolo si potrebbe praticamente saltare. Per completezza, mostriamo comunque che qui si ottiene un totale di $\qty{50}{\ohm}$.

Il partitore di tensione composto dalle due resistenze da $\qty{330}{\ohm}$ ciascuna ha in totale:

$R_\mathrm{T}=\qty{330}{\ohm}+\qty{330}{\ohm}=\qty{660}{\ohm}$

Questo è in parallelo con $R_1=\qty{54,1}{\ohm}$:

$R_\mathrm{in}=R_1\parallel R_\mathrm{T}$

$R_\mathrm{in}=\frac{\qty{54,1}{\ohm}\cdot\qty{660}{\ohm}}{\qty{54,1}{\ohm}+\qty{660}{\ohm}}\approx\qty{50}{\ohm}$

Il circuito costituisce quindi approssimativamente un carico di $\qty{50}{\ohm}$.

All'uscita si misurano $\qty{14,9}{\volt}$ di tensione continua. A causa della tensione diretta del diodo al silicio di $\qty{0,7}{\volt}$, il valore di picco RF all'ingresso del diodo deve essere maggiore di questo valore:

$\hat U_\mathrm{D}=\qty{14,9}{\volt}+\qty{0,7}{\volt}=\qty{15,6}{\volt}$

Il diodo si trova al punto centrale del partitore di tensione composto dalle due resistenze identiche da $\qty{330}{\ohm}$. Qui è quindi presente solo metà della tensione d'ingresso RF. Il valore di picco all'ingresso è quindi:

$\hat U_\mathrm{in}=2\cdot\qty{15,6}{\volt}=\qty{31,2}{\volt}$

Per il calcolo della potenza abbiamo bisogno del valore efficace:

$U_\mathrm{eff}=\frac{\hat U_\mathrm{in}}{\sqrt{2}}=\frac{\qty{31,2}{\volt}}{\sqrt{2}}\approx\qty{22,1}{\volt}$

Da ciò si ricava la potenza RF:

$P=\frac{U_\mathrm{eff}^2}{R_\mathrm{in}}=\frac{(\qty{22,1}{\volt})^2}{\qty{50}{\ohm}}\approx\qty{9,7}{\watt}$

La potenza d'ingresso RF è quindi di circa $\qty{9,7}{\watt}$.