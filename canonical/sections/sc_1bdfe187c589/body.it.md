Per un dipolo a semionda risonante, alimentato al centro, nello spazio libero, l'impedenza di alimentazione idealizzata è di circa $\qty{73,1}{\ohm}$ e quindi approssimativamente $\qty{75}{\ohm}$. Questo valore è già nell'ordine di grandezza dei $\qty{50}{\ohm}$ desiderati, ma non coincide esattamente. Se un tale dipolo viene alimentato direttamente con una linea di alimentazione da $\qty{50}{\ohm}$, si verifica quindi un leggero disadattamento. Per una trasmissione di potenza ottimale o un ROS il più basso possibile, anche per un dipolo può quindi essere utile un adattamento. Ciò vale in linea di principio anche per altezze di installazione di circa una lunghezza d’onda o più, mentre l'impedenza di alimentazione effettiva può variare leggermente a seconda dello spessore del filo, dell'ambiente e dell'altezza di installazione, come vedremo tra poco.

<margin>
[picture:788:e_fusspunktimpedanz_dipol:Impedenza al punto di alimentazione di un dipolo in funzione dell'altezza di installazione (Simulato con NECPP)]
</margin>

[question:EG207]

A causa dell'interazione con il terreno dovuta a un'altezza di installazione inferiore, l'impedenza di alimentazione di un dipolo alimentato al centro si muove nell'intervallo da $\qty{40}{\ohm}$ a $\qty{90}{\ohm}$, come mostrato nella figura [ref:e_fusspunktimpedanz_dipol].

[question:EG208]
[question:EG209]

Se si realizza un dipolo come dipolo ripiegato, la tensione applicata raddoppia a causa delle sezioni d'antenna collegate in serie ma parzialmente in parallelo, e la corrente richiesta si dimezza. Ciò corrisponde a un quadruplicamento dell'impedenza di alimentazione. Pertanto, un dipolo ripiegato ha un'impedenza al punto di alimentazione di circa $\qty{240}{\ohm}$ a $\qty{300}{\ohm}$.

[question:EG210]

---

Per un'antenna Groundplane, invece, uno dei bracci del dipolo viene omesso e sostituito con una terra con la minima resistenza possibile. Qui si ottiene quindi una resistenza di alimentazione di $\frac{\qty{73,1}{\ohm}}{2} \approx \qty{37}{\ohm}$, che corrisponde alla metà della resistenza di alimentazione di un dipolo nello spazio libero. Per antenne Groundplane con radiali piegati verso il basso di $\qty{45}{\degree}$, grazie all'irradiazione aggiuntiva dei radiali, si ottiene una resistenza di alimentazione di circa $\qty{50}{\ohm}$, quindi non è necessario alcun ulteriore adattamento ai comuni cavi coassiali. Pertanto, l'impedenza al punto di alimentazione di una Groundplane è compresa tra $\qty{30}{\ohm}$ e $\qty{50}{\ohm}$.

<indepth>
Con una messa a terra insufficiente o interazione con il terreno, per un'antenna Groundplane, anche con radiali posati orizzontalmente (ad esempio sulla superficie terrestre), può risultare una resistenza di alimentazione superiore a $\qty{37}{\ohm}$. La resistenza aggiuntiva deriva quindi dalle perdite nel terreno.
</indepth>

[question:EG211]
