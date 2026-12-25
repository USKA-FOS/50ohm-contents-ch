Nella modulazione di fase, la fase di un'onda portante viene modificata in dipendenza dal segnale modulante. Ciò significa che lo sfasamento dell'onda portante varia direttamente in proporzione all'ampiezza del segnale modulante. Questa variazione di fase si mantiene nel corso del segnale e varia rispetto all'onda portante originale secondo uno schema specifico. Il risultato è un segnale sinusoidale il cui «scostamento» (fase) si adatta continuamente, senza che cambi l'ampiezza del segnale.

La modulazione di fase può essere immaginata visivamente come lo spostamento della curva sinusoidale lungo l'asse del tempo, dove ogni variazione di fase è controllata dal segnale modulante. Più forte è l'ampiezza del segnale modulante, più si sposta la fase del segnale portante.

La modulazione di fase e la modulazione di frequenza appartengono entrambe al gruppo delle tecniche di modulazione angolare, poiché entrambe influenzano l'angolo dell'onda portante. La differenza sta nel fatto che nella modulazione di frequenza viene influenzata direttamente la frequenza, mentre nella modulazione di fase viene influenzata direttamente la fase.

Ciò è particolarmente evidente con un segnale rettangolare come segnale utile: nella modulazione di fase, ogni fronte del rettangolo provoca un salto di fase immediato del segnale portante, mentre nella modulazione di frequenza il fronte del segnale innesca solo un cambio di frequenza – la conseguente variazione di fase si genera indirettamente, accumulandosi in modo continuo nel tempo.

<margin>
[picture:907:a_phasenmodulation:Modulazione di fase con inversione della fase]
</margin>

<webonly>
<margin>
[include:applet_pm]
</margin>
</webonly>

<indepth>
Per gli interessati alla matematica: nella modulazione di fase, il segnale utile $m(t)$ ha un'influenza diretta sulla fase, ad esempio:

$\varphi(t) = m(t)$

Il segnale modulato ha la forma

$s(t) = A_c \cos(2\pi f_c t + \varphi(t))$

dove $A_c$ è l'ampiezza, $f_c$ la frequenza portante e $\varphi(t)$ la fase modulata.

Le due tipologie di modulazione FM e PM sono strettamente correlate: la modulazione di fase di un segnale ha indirettamente come conseguenza una variazione della frequenza, e viceversa la modulazione di frequenza genera una variazione della fase. Matematicamente, la relazione tra frequenza e fase può essere espressa dalla seguente equazione:

$f_i(t) = f_c + \frac{1}{2\pi} \cdot \frac{d\varphi(t)}{dt}$

Ciò significa che la deviazione di frequenza dalla portante è proporzionale alla derivata temporale della fase. La *derivata* indica quanto velocemente una grandezza cambia nel tempo, cioè la pendenza della sua curva in ogni istante. Se la fase cambia rapidamente, la frequenza si discosta fortemente dalla frequenza portante; se la fase rimane costante, la derivata è zero e il segnale oscilla esattamente a $f_c$.

È quindi possibile realizzare la modulazione di frequenza attraverso la modulazione di fase, integrando il segnale utile $m(t)$. L'*integrale* è l'inverso della derivata: somma i valori di $m(t)$ nel tempo.

$\varphi(t) = 2\pi \int m(t) \, dt$

Il risultato viene poi inserito come $\varphi(t)$ nella funzione portante.
</indepth>

[question:AE313]