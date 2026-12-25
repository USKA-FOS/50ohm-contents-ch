Abbiamo già conosciuto il concetto di potenza come prodotto di corrente e tensione ($P = U \cdot I$). Qui approfondiamo ulteriormente questo argomento, tra l'altro occupandoci della trasformazione di formule.

---

A tal fine consideriamo il circuito nella figura [ref:e_leistung_r]. Mostra come in una resistenza la potenza elettrica venga convertita in calore. Supponendo che le grandezze $P$ e $R$ siano note, è possibile determinare la tensione $U$ utilizzando la formula della potenza ($P = U \cdot I$) e la legge di Ohm ($U = R \cdot I$).

<margin>
[picture:1013:e_leistung_r:La potenza viene convertita in calore sulla resistenza $R$]
</margin>
  
---

<tip>
Nella [raccolta di formule dell'UFCOM](https://www.bakom.admin.ch/de/amateurfunk-pruefungen#Zugelassene-Hilfsmittel-f%C3%BCr-die-Amateurfunkpr%C3%BCfungen) si trovano solo le formule di base. La trasformazione di formule semplici fa parte del materiale d'esame e deve essere padroneggiata. All'esame è disponibile carta per appunti.
</tip>
  
Innanzitutto trasformiamo l'equazione della legge di Ohm rispetto alla corrente:

$\begin{align*} U &= R \cdot I &\quad\quad\quad &|~: R\\ \frac{U}{R} &= \frac{\cancel{R} \cdot I}{\cancel{R}}\\[1.5ex] I &= \frac{U}{R} \end{align*}$

Sostituendo questa espressione per $I$ nella nostra formula della potenza, otteniamo:

$\begin{split} P &= U \cdot \frac{U}{R}\\P&=\frac{U^2}{R} \end{split}$

Risolviamo questa equazione rispetto a $U^2$ moltiplicando entrambi i membri per R:

$\begin{align*} P &= \frac{U^2}{R} &\quad\quad\quad &|~\cdot R\\ U^2 &= P \cdot R\end{align*}$

Ora vogliamo determinare la tensione $U$. A tal fine applichiamo l'operazione inversa dell'elevamento al quadrato, cioè l'estrazione della radice quadrata. Così otteniamo:

$\begin{align*} U^2 &= P \cdot R &\quad\quad\quad &|~\sqrt{~~}\\ U &= \sqrt{P \cdot R}\end{align*}$

In alcune domande d'esame è importante riconoscere le giuste relazioni. Utilizzando la raccolta di formule, la soluzione corretta può essere sempre derivata.

[question:EB504]
  
Anche per la corrente $I$ è possibile derivare la relazione tra corrente $I$, resistenza $R$ e potenza $P$ sostituendo la legge di Ohm nella formula della potenza.

Partiamo dalle due equazioni $P = U \cdot I$ e $U = R \cdot I$. Sostituendo la seconda equazione nella prima per $U$, si ottiene:

$\begin{split} P &= R \cdot I \cdot I\\ P &= I^2 \cdot R \end{split}$

Risolviamo rispetto a $I^2$ dividendo entrambi i membri per R: 

$\begin{align*} P &= I^2 \cdot R &\quad\quad\quad &|~:~R\\ I^2 &= \frac{P}{R} \end{align*}$

Nell'ultimo passaggio estraiamo poi la radice:

$\begin{align*} I^2 &= \frac{P}{R} &\quad\quad\quad &|~\sqrt{~~}\\ I &= \sqrt{\frac{P}{R}}\end{align*}$

[question:EB505]

Se si conosce la potenza $P$ e la corrente $I$ o la tensione $U$, si può sempre calcolare anche la resistenza $R$.

Conosciamo già:

$P=\frac{U^2}{R}$

Risolviamo rispetto a R moltiplicando entrambi i membri dell'equazione per R e poi dividendo per P:

$R = \frac{U^2}{P}$

D'altra parte è $P = I^2 \cdot R$. Dividiamo entrambi i membri per $I^2$ e otteniamo l'espressione cercata:

$R = \frac{P}{I^2}$

[question:EB506]

Tutte le relazioni precedentemente presentate della tecnica della tensione continua tra potenza, corrente e tensione valgono anche per la corrente alternata. Tuttavia, in questo caso devono essere utilizzati i valori efficaci di corrente e tensione. Nel capitolo [sec:spitze_effektiv_wert] viene spiegato come calcolare il valore efficace dal valore di picco: 

$U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}\quad \text{ risp. }\quad \hat{U} = U_\text{eff} \cdot \sqrt{2}$

[question:EB503]

Ciò significa che con tutte le formule precedentemente derivate possiamo ora calcolare anche i seguenti esercizi dal mondo dell'alta frequenza – cioè della tensione alternata.

%%%%%

[question:EB507]

Il valore efficace qui è $U_\text{eff} = \qty{100}{\volt}$. La resistenza di terminazione è $\qty{50}{\ohm}$ (pura resistenza attiva). Cercata è la potenza sul carico.

$P = \frac{U^2}{R} =\frac{(\qty{100}{\volt})^2}{\qty{50}{\ohm}} = \qty{200}{\watt}$

%%%%%

[question:EB508]

Anche se la corrente è nota, si può calcolare con la formula nota $P = I^2 \cdot R$. Sostituiamo:
  
$P = (\qty{2}{\ampere})^2 \cdot \qty{50}{\ohm} = \qty{200}{\watt}$

%%%%%

[question:EB509]

Per calcolare la potenza che viene convertita in una resistenza da $\qty{100}{\ohm}$, ai cui capi cade una tensione di $\qty{10}{\volt}$, usiamo di nuovo:

$P = \frac{U^2}{R} = \frac{(\qty{10}{\volt})^2}{\qty{100}{\ohm}} = \qty{1}{\watt} $

%%%%%

[question:EB510]

Rispondere a questa domanda richiede un certo ragionamento. Sono indicate sia una massima tenuta in tensione ($\qty{700}{\volt}$) che una potenza massima ($\qty{1}{\watt}$). Ci si chiede solo quale limite viene raggiunto per primo se aumentiamo la tensione.

Calcoliamo innanzitutto la tensione che deve essere presente ai capi della resistenza ($\qty{10}{\kilo\ohm}$) affinché venga raggiunta esattamente la potenza ammissibile. A tal fine calcoliamo (derivazione sopra):

$U = \sqrt{P \cdot R} = \sqrt{\qty{1}{\watt} \cdot \qty{10000}{\ohm}} = \qty{100}{\volt}$

Questa è già la massima tensione continua cercata!

%%%%%

[question:EB511]

Qui il percorso di calcolo è lo stesso dell'esercizio precedente, solo i valori numerici sono diversi:

$U = \sqrt{P \cdot R} = \sqrt{\qty{6}{\watt} \cdot \qty{10^5}{\ohm}} \approx \qty{774,6}{\volt} \approx \qty{775}{\volt}$

%%%%%

[question:EB512]

Se sono dati il valore della resistenza e la massima capacità di carico e viene chiesta la corrente massima, usiamo la relazione:

$I = \sqrt{\frac{P}{R}} =  \sqrt{\frac{\qty{23}{\watt}}{\qty{120}{\ohm}}} \approx \qty{0,4378}{\ampere} \approx \qty{438}{\milli\ampere}$

[question:EB513]

In questa domanda viene utilizzato un oscilloscopio per misurare la tensione picco-picco sul carico. Questa tensione è $U_\text{SS} = \qty{25}{\volt}$. Ciò significa che la tensione di picco è $\hat{U} = \qty{12,5}{\volt}$ Calcoliamo innanzitutto il valore efficace della tensione:

$U_\text{eff} = \frac{\hat{U}}{\sqrt{2}} = \frac{\qty{12,5}{\volt}}{\sqrt{2}} \approx \qty{8,84}{\volt}$

Allora la corrente efficace (legge di Ohm) è:

$I_\text{eff} = \frac{U_\text{eff}}{R} = \frac{\qty{8,84}{\volt}}{\qty{1000}{\ohm}} \approx \qty{8,8}{\milli\ampere}$

Con questo si potrebbe anche calcolare la potenza efficace, ma la domanda qui non arriva così lontano.

---

[question:EB514]

La risposta a questa domanda infine può essere calcolata molto bene a mente. Qui 11 resistenze uguali, come mostrato nella figura [ref:e_dummyload_11], sono collegate in parallelo. Ciò significa che la corrente attraverso ogni singola resistenza è $1/11$ della corrente totale. Quindi anche la potenza su ogni resistenza è solo $1/11$ della potenza totale.

Quindi la potenza totale ammissibile è $11 \cdot \qty{5}{\watt} =\qty{55}{\watt}$.

<margin>
[picture:1014:e_dummyload_11:Dummyload composto da 11 resistenze di uguale dimensione]
</margin>
