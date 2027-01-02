Analizziamo da sinistra a destra cosa fa il circuito con il watt introdotto.

Innanzitutto si vede un collegamento in parallelo di resistori da $\qty{110}{\ohm}$, $\qty{110}{\ohm}$ e due da $\qty{330}{\ohm}$. Sappiamo che in un sistema da $\qty{50}{\ohm}$ la resistenza d'ingresso deve essere anch'essa $\qty{50}{\ohm}$. Se si vuole, si può comunque verificare e calcolare la rete di resistenze.

Secondo la raccolta di formule:

$\frac{1}{R} = \frac{1}{110} + \frac{1}{110} + \frac{1}{2 \cdot 330}$

Quindi $R = \frac{660}{13} \approx \qty{50}{\ohm}$

Introducendo ora $\qty{1}{\watt}$ in questo collegamento in parallelo, si ottiene:

$U = \sqrt{P \cdot R} = \sqrt{\qty{1}{\watt} \cdot \qty{50}{\ohm}} \approx \qty{7,07}{\volt}$

Per il diodo conta solo la semionda positiva, cioè la tensione di picco:

$\hat{U} = U \cdot \sqrt{2} \approx \qty{10}{\volt}$

La tensione d'ingresso viene dimezzata dal partitore di tensione $2 \cdot \qty{330}{\ohm}$ e poi ridotta di $U_F$:

$U_A = \frac{\hat{U}}{2} - U_F = \qty{5}{\volt} - \qty{0,23}{\volt} \approx \qty{4,8}{\volt}$