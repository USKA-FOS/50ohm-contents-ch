Nella sezione [sec:spannungsquelle] abbiamo già conosciuto le sorgenti di tensione. Iniziamo occupandoci della sorgente di corrente, prima di esaminare più in dettaglio la resistenza interna delle sorgenti di tensione e di corrente.

Analogamente alla sorgente di tensione, una sorgente di corrente garantisce di fornire, per quanto possibile, una corrente costante. La figura [ref:a_isource_schematic] mostra il suo schema equivalente.

<margin>
[picture:1058:a_isource_schematic:Schema equivalente sorgente di corrente $R_i$ alta impedenza]
</margin>

<indepth>
Considerazione di una sorgente di corrente costante usando come esempio un alimentatore da laboratorio:

[photo:298:a_Strombegrenzung:Alimentatore da laboratorio con limitazione di corrente impostata a $\qty{500}{\milli\ampere}$]

Negli alimentatori da laboratorio è integrata una limitazione di corrente, cioè se la corrente di carico supera una corrente massima, la tensione ai morsetti viene ridotta in modo che la corrente di carico rimanga costante. Ciò corrisponde alla funzione di una sorgente di corrente costante -- In caso di cortocircuito ai morsetti di uscita, scorre la corrente massima impostata.
</indepth>

Una sorgente di corrente costante ideale fornisce una corrente continua costante indipendentemente dal carico collegato. In teoria ciò è possibile con una resistenza interna infinita. Nella pratica le sorgenti di corrente hanno una resistenza interna molto alta.

<margin>
[picture:1018:a_vsource_schematic:Schema equivalente sorgente di tensione]
</margin>

---

La figura [ref:a_vsource_schematic] mostra lo schema equivalente di una sorgente di tensione. La resistenza interna $R_i$ è in serie con la sorgente di tensione ideale e in condizioni ideali dovrebbe essere $\qty{0}{\ohm}$. Nella pratica le sorgenti di tensione hanno una piccola resistenza interna.

[question:AB201]

Quando una sorgente di tensione reale viene caricata con $R_L$, la tensione ai morsetti $U_k$ diminuisce. La causa è la resistenza interna presente $R_i$ di questa sorgente di tensione. Attraverso di essa si forma praticamente un partitore di tensione. Poiché la tensione della sorgente $U_q$ a vuoto, cioè senza carico, è $U_q=U_L$, questa viene anche chiamata tensione a vuoto.

Con un multimetro la resistenza interna non è misurabile, ma può essere determinata per via teorica tramite la legge di Ohm (cfr. raccolta di formule):

$R_i = \frac{\Delta U}{\Delta I}$

Per il calcolo sono necessari due casi di carico:
1. Vuoto senza carico: $I = \qty{0}{\ampere}$ e $U_L = U_q$
2. Carico con $R_L$: Misuriamo $I_L$ e $U_L$

Attraverso la variazione di tensione ($\Delta U = U_q~-~U_L$) ai morsetti e la variazione della corrente di carico ($\Delta I = I_L~-~\qty{0}{\ampere}$), la resistenza interna può essere calcolata secondo la formula sopra.

$R_i = \frac{\Delta U}{\Delta I} = \frac{U_q - U_L}{I_L-\qty{0}{\ampere}} = \frac{U_q - U_L}{I_L}$

Con questa conoscenza possiamo rispondere alle seguenti domande d'esame:

[question:AB205]
[question:AB206]
[question:AB207]
[question:AB208]

Riassumiamo:

* Le sorgenti di tensione dovrebbero avere una resistenza interna molto bassa $R_i \ll R_L$, idealmente: $\qty{0}{\ohm}$, così la tensione d'uscita rimane invariata sotto carico. Se la tensione ai morsetti rimane costante sotto carico, si parla di adattamento di tensione.
* Le sorgenti di corrente dovrebbero avere una resistenza interna molto alta $R_i \gg R_L$. Caso ideale: $\qty{\infty}{\ohm}$, così la corrente di carico rimane costante al variare della resistenza di carico, per questo si parla anche di adattamento di corrente.

[question:AB203]
[question:AB204]

---

Quando una sorgente di tensione deve emettere la massima potenza a un carico, si parla di adattamento di potenza. Ciò è importante ad esempio anche per un trasmettitore, che dovrebbe trasferire la massima potenza possibile a un'antenna.

Il massimo trasferimento di potenza si ottiene quando

$R_i = R_L$

vale, cioè quando la resistenza interna e la resistenza di carico sono uguali.

In questo caso la tensione della sorgente si distribuisce equamente tra resistenza interna e carico. Di conseguenza, sul carico si ottiene il prodotto massimo tra tensione e corrente e quindi la potenza più grande possibile.

La figura [ref:a_Leistungsanpassung] mostra la potenza normalizzata sul carico in dipendenza dal rapporto $R_L/R_i$. Il massimo viene raggiunto esattamente a $R_L/R_i = 1$, cioè quando la resistenza interna e la resistenza di carico sono uguali. Tuttavia, il rendimento nell'adattamento di potenza è solo del $\qty{50}{\percent}$, poiché la stessa potenza viene dissipata sia sul carico che sulla resistenza interna.

<margin>
[picture:1077:a_Leistungsanpassung:Adattamento di potenza ottimale a $R_i = R_L$, qui il quoziente $\frac{R_L}{R_i}=1$ e quindi viene emessa la massima potenza sul carico. Il grafico è logaritmico.]
[picture:937:a_Leistungsanpassung:Potenza d'uscita ottimale a $\qty{50}{\ohm}$ resistenza di carico con una resistenza interna di $\qty{50}{\ohm}$. Il grafico non è logaritmico.]
</margin>

<indepth>
Anche le sorgenti di tensione alternata, ad esempio i generatori sinusoidali, possiedono una resistenza interna, indicata sulla presa d'uscita.
[photo:292:Sinusgenerator 50 Ohm:Generatore sinusoidale con resistenza interna di 50 ohm]
</indepth>

% GGF deve andare da un'altra parte?
<indepth>
Il valore di $\qty{50}{\ohm}$, frequentemente utilizzato nella tecnica delle alte frequenze, è un compromesso tecnico tra il massimo trasferimento di potenza e perdite il più possibile ridotte nelle linee.

I cavi coassiali con un'impedenza caratteristica di circa $\qty{30}{\ohm}$ possono trasmettere potenze particolarmente elevate, poiché la corrente nel cavo è distribuita in modo più ridotto. I cavi con circa $\qty{77}{\ohm}$ invece hanno le minori perdite per attenuazione e sono particolarmente adatti per una trasmissione del segnale con basse perdite.

Il valore oggi molto diffuso di $\qty{50}{\ohm}$ si trova tra i due ottimi e rappresenta un buon compromesso tra elevato trasferimento di potenza, perdite moderate e una costruzione pratica del cavo. Per questo i $\qty{50}{\ohm}$ si sono affermati come standard nella tecnica radio.

Se un trasmettitore, un cavo e un'antenna sono ciascuno adattati a $\qty{50}{\ohm}$, allora la potenza viene trasferita in modo ottimale e le riflessioni sulla linea vengono minimizzate.

[picture:1078:a_50ohm:50 ohm come compromesso tra massimo trasferimento di potenza e perdite minime nella tecnica delle alte frequenze]

Ora sai anche perché la nostra piattaforma si chiama 50ohm.de: vogliamo aiutarti a padroneggiare le domande d'esame e così raggiungere la potenza ottimale nell'esame 🤓
</indepth>

[question:AG401]
[question:AB202]
