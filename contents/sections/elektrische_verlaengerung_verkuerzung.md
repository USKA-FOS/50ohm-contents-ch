Per le antenne dobbiamo distinguere tra *lunghezza meccanica* e *lunghezza elettrica*. La lunghezza meccanica è semplicemente la lunghezza effettivamente misurabile del filo o del radiatore dell'antenna. La lunghezza elettrica, invece, descrive quanto l'antenna appare lunga elettricamente alla frequenza considerata. Può essere modificata, tra l'altro, tramite bobine e condensatori, senza che sia necessario cambiare la lunghezza meccanica del radiatore.

Consideriamo dapprima le antenne in prossimità della loro risonanza fondamentale. Un dipolo a semionda è risonante approssimativamente a una lunghezza totale di $\lambda/2$, una Groundplane con un singolo radiatore verticale approssimativamente a una lunghezza del radiatore di $\lambda/4$. Se un'antenna di questo tipo è troppo corta per la frequenza desiderata, la sua impedenza di alimentazione presenta una componente reattiva *capacitiva*. Una bobina può compensare questa componente reattiva capacitiva. Si parla allora di *allungamento elettrico* dell'antenna. Se invece l'antenna è troppo lunga per la frequenza desiderata, la sua impedenza di alimentazione presenta una componente reattiva *induttiva*. Questa può essere compensata con un condensatore. Si parla allora di *accorciamento elettrico*. Una bobina quindi allunga elettricamente un'antenna, un condensatore la accorcia elettricamente. La lunghezza meccanica del radiatore rimane inalterata.

<margin>
[picture:1134:a_5_8_lambda_strahlung:Diagramma di radiazione e distribuzione di corrente di antenne verticali con terra ideale]
</margin>

---

Un esempio interessante è l'antenna verticale $\frac{5}{8}\lambda$ con una lunghezza equivalente di $\qty{0,625}{\lambda}$ (cfr. figura [ref:a_5_8_lambda]). Il radiatore è quindi meccanicamente circa 2,5 volte più lungo di quello di una normale Groundplane $\frac{\lambda}{4}$ ($\qty{0,25}{\lambda}$). La maggiore lunghezza del radiatore modifica vantaggiosamente il diagramma di radiazione verticale, come mostrato in figura [ref:a_5_8_lambda_strahlung]: più potenza irradiata viene concentrata verso l'orizzonte, meno viene irradiata verso l'alto o il basso. Ciò comporta generalmente, per collegamenti terrestri a parità di potenza, una maggiore portata. Una lunghezza del radiatore di circa $\frac{5}{8} \lambda$ è ottimale per questo effetto: se il radiatore viene ulteriormente allungato, si perde di nuovo più potenza verso l'alto e il basso.

Tuttavia, questa antenna alla lunghezza del radiatore di $\frac{5}{8}\lambda=\qty{0,625}{\lambda}$ non è risonante. Per la risonanza, la lunghezza del radiatore dovrebbe essere accorciata a $\frac{\lambda}{2}=\qty{0,5}{\lambda}$ o allungata a $\frac{3}{4}\lambda=\qty{0,75}{\lambda}$. Entrambe le opzioni porterebbero a meno potenza all'orizzonte. Si consiglia, per la migliore direttività, di mantenere la lunghezza del radiatore a $\frac{5}{8}\lambda$ e di ottenere la risonanza elettricamente, cioè di allungare elettricamente l'antenna. Una delle diverse possibilità per farlo è una bobina al punto di alimentazione. La bobina fornisce una componente reattiva induttiva che compensa la componente reattiva capacitiva del radiatore $\frac{5}{8}\lambda$. L'impedenza così ottenuta è molto simile all'impedenza di un'antenna con lunghezza del radiatore $\frac{3}{4}\lambda=\qty{0,75}{\lambda}$.

<margin>
[picture:650:a_5_8_lambda:Antenna verticale $\frac{5}{8}\lambda$]
</margin>

[question:AG106]

---

Viceversa, un'antenna che meccanicamente è leggermente troppo lunga in prossimità della sua risonanza fondamentale può essere elettricamente accorciata tramite un condensatore (cfr. figura [ref:a_verkuerzung]). Il condensatore fornisce una componente reattiva capacitiva e compensa così la componente reattiva induttiva del radiatore troppo lungo.

[question:AG107]

<margin>
[picture:563:a_verkuerzung:Antenna verticale con condensatore di accorciamento]
</margin>

---

Anche per un dipolo si può inizialmente stimare in base alla sua lunghezza meccanica se per la risonanza fondamentale desiderata è necessario un allungamento o un accorciamento elettrico.

[question:AG108]