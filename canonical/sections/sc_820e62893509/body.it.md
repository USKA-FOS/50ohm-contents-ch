%TODO eventualmente spostare il capitolo altrove

[index:radiatore isotropico] [index:radiatore isotropico]

Nella [sec:dezibel_1] si accenna che i suffissi $\unit{\dBd}$ e $\unit{\dBi}$, utilizzati per indicare il guadagno d'antenna, designano il riferimento sottostante. In questo caso, il valore in decibel non si riferisce a una potenza o tensione, ma a un particolare radiatore di riferimento. Sono comuni $\unit{\dBi}$, riferito al radiatore sferico isotropico, e $\unit{\dBd}$, riferito al dipolo a semionda.

Il *radiatore isotropico* (cfr. figura [ref:e_Kugelstrahler]) è un'antenna ideale, ipotetica, che irradia con la stessa intensità in tutte le direzioni. Se un'antenna reale presenta una direttività, l'irradiazione è più forte in certe direzioni e più debole in altre rispetto a quanto sarebbe con il radiatore isotropico ipotetico.

<margin>
[picture:751:e_Kugelstrahler:Radiatore isotropico al centro di una sfera, che produce la stessa potenza irradiata in tutti i punti della superficie sferica]
</margin>

Il guadagno in una direzione (ad esempio la direzione del lobo principale, che è la direzione del massimo guadagno d'antenna) rispetto a un radiatore isotropico può essere espresso in decibel $\unit{\dB}$. Invece di $\unit{\dB}$ si scrive $\unit{\dBi}$ per chiarire che ci si riferisce al radiatore isotropico.

[question:EG220]

Anche un semplice dipolo a semionda ha un guadagno, poiché irradia perpendicolarmente al conduttore con $\qty{2,15}{\dB}$ in più rispetto a quanto farebbe un radiatore isotropico. Di conseguenza, un dipolo a semionda ha un guadagno di $\qty{2,15}{\dBi}$.

Occasionalmente interessa il guadagno che supera quello di un dipolo a semionda, cioè il guadagno rispetto a un dipolo a semionda. Questo si indica in $\unit{\dBd}$, dove la $\text{d}$ sta per dipolo. Un dipolo a semionda ha quindi un guadagno di $\qty{0}{\dBd}$. Antenne con guadagno maggiore di un dipolo a semionda hanno un guadagno superiore a $\qty{0}{\dBd}$ e antenne con guadagno inferiore a quello di un dipolo a semionda hanno corrispondentemente meno di $\qty{0}{\dBd}$.

Confrontiamo ancora una volta il guadagno di un dipolo a semionda espresso in $\unit{\dBi}$ e in $\unit{\dBd}$: il dipolo a semionda ha nella direzione del lobo principale un guadagno di $\qty{2,15}{\dBi}$, poiché irradia $\qty{2,15}{\dB}$ più forte del radiatore isotropico. Espresso in $\unit{\dBd}$ è invece $\qty{0}{\dBd}$. L'espressione in $\unit{\dBi}$ è sempre di $\qty{2,15}{\dB}$ superiore a quella in $\unit{\dBd}$.

Questo è riportato anche nella raccolta di formule:

$g_i = g_d + \qty{2,15}{\dB}$

[question:EG221]
