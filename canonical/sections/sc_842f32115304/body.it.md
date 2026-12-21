[index:Elektrisches Feld]

Il fenomeno fisico che rende possibili i segnali radio è il campo elettromagnetico. Il fatto che questo campo possa propagarsi nello spazio vuoto, senza un mezzo di supporto, è stata una delle scoperte più significative del XIX secolo.

<margin>
Per lungo tempo la fisica ha creduto nell'esistenza di un «etere», presente ovunque, in cui le onde elettromagnetiche si propagano come il suono nell'aria. Questa idea era sbagliata, ma nel linguaggio comune il termine è rimasto, ad esempio, ci sediamo al ricevitore e *ascoltiamo nell'etere*.
</margin>

---

Come suggerisce il nome, il campo elettromagnetico è composto da due componenti, il campo elettrico e il campo magnetico. Quando il campo elettrico e il campo magnetico variano nel tempo, entrambe le componenti del campo si presentano sempre insieme.

Cominciamo però con il campo elettrico costante nel tempo, chiamato anche campo statico. Il campo elettrico è generalmente indicato con la lettera $E$.

<margin>
[picture:881:e_plattenkondensator: Un condensatore a piastre con tensione applicata e campo elettrico omogeneo]
</margin>

---

La figura [ref:e_plattenkondensator] mostra schematicamente un *condensatore a piastre*, ai cui terminali è applicata una tensione $U$. Le piastre sono isolate tra loro, non scorre corrente. La tensione fa sì che sulla piastra sinistra si accumulino portatori di carica positivi e su quella destra negativi. Tra le due piastre si forma un campo elettrico statico $E$. Supponiamo che l'estensione delle piastre in lunghezza e larghezza sia molto maggiore della loro distanza, allora l'intensità del campo è indipendente dalla posizione — parliamo di un campo *omogeneo*. L'intensità del campo elettrico può quindi essere calcolata molto semplicemente:

$E = \frac{U}{d}$

dove $d$ è la distanza tra le piastre.

<unit>
Dall'equazione $E = \frac{U}{d}$ si ricava anche l'unità di misura dell'intensità del campo elettrico: $\unit{\volt\per\meter}$
</unit>

[question:EB101]
[question:EA103]

---

Per calcolare l'intensità del campo elettrico in un condensatore a piastre, dobbiamo conoscere la tensione applicata e la distanza tra le piastre. I condensatori a piastre sono ampiamente utilizzati negli accordatori d'antenna.

<danger>
In queste domande è essenziale prestare attenzione all'unità di misura corretta!
</danger>

[question:EB102]

Qui si può semplicemente calcolare con la formula di cui sopra:

$E = \frac{\qty{9}{\volt}}{\qty{0,6}{\centi\meter}} = \frac{\qty{9}{\volt}}{\qty{0,006}{\meter}} = \qty{1500}{\volt\per\meter}$

Possiamo immaginarci un *condensatore ad avvolgimento* come un condensatore a piastre con piastre molto larghe, che sono state avvolte. Tra le piastre c'è però uno strato isolante, il *materiale dielettrico/isolante*. Esso aumenta la *capacità* del condensatore — la capacità di immagazzinare cariche. Tuttavia, il materiale dielettrico non influisce sul calcolo dell'intensità del campo all'interno.

[question:EB103]

Anche per questa domanda utilizziamo nuovamente la nostra formula:

$E = \frac{\qty{300}{\volt}}{\qty{0,15}{\milli\meter}} = \frac{\qty{300}{\volt}}{\qty{0,00015}{\meter}} = \qty{2000000}{\volt\per\meter} = \qty{2000}{\kilo\volt\per\meter}$

I materiali dielettrici possono sopportare solo un'intensità di campo elettrico limitata prima di perdere la loro capacità di isolamento. L'intensità di campo limite alla quale ciò avviene è chiamata anche *intensità di campo di scarica disruptiva*. Se conosciamo l'intensità di campo di scarica disruptiva e lo spessore del materiale dielettrico, possiamo calcolare la tensione massima che il condensatore può sopportare.

Se l'intensità di campo di scarica disruptiva è $E_d$ e lo spessore del materiale dielettrico è *d*, allora la tensione di scarica disruptiva è:

$U_d =E_d \cdot d$

[question:EB104]

Qui calcoliamo con la formula di cui sopra (attenzione alle unità di misura!):

$\begin{split} U_d &= \qty{400}{\kilo\volt\per\centi\meter} \cdot \qty{0,15}{\milli\meter} \\ &= \qty{40000000}{\volt\per\meter} \cdot \qty{0,00015}{m} \\ &= \qty{6000}{\volt} \\ &= \qty{6}{\kilo\volt} \end{split}$

---

Un'altra importante abilità è distinguere le linee di campo elettrico dalle linee di campo magnetico, che verranno trattate in seguito, negli schemi.

Con una semplice regola empirica è abbastanza facile: le linee di campo elettrico hanno un inizio e una fine, le linee di campo magnetico no! La direzione del campo elettrico va sempre dal potenziale più positivo a quello più negativo.

[question:EB105]

<margin>
[picture:884:e_feldlinien_vertikalantenne:Linee di campo su un'antenna verticale]
</margin>