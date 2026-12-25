Per i segnali sinusoidali di corrente alternata, la potenza viene calcolata dai valori efficaci di corrente e tensione. Pertanto, non si possono semplicemente utilizzare la tensione picco-picco $U_\text{SS}$ o la tensione di picco $\hat{U}$.

<margin>
[picture:834:a_wechselstrom_leistung:Valori efficaci per il calcolo della potenza]
</margin>

Quindi, per il calcolo della potenza si ottiene:
$P_\text{corrente alternata} = U_\text{eff} \cdot I_\text{eff} = \dfrac{{U_\text{eff}}^2}{R} = I_\text{eff}^2 \cdot R$


Tuttavia, per i segnali sinusoidali vale anche:

$U_\text{eff} = \dfrac {\hat{U}} {\sqrt{2}} = \dfrac {U_\text{SS}} {2 \cdot \sqrt{2}}$ 
$I_\text{eff} = \dfrac {\hat{I}} {\sqrt{2}} = \dfrac {I_\text{SS}} {2 \cdot \sqrt{2}}$ 

Di conseguenza, per i segnali sinusoidali si ottengono le seguenti relazioni, in cui è possibile calcolare anche con valori di picco e valori picco-picco:

$\begin{split} P_\text{corrente alternata} &=  U_\text{eff} \cdot I_\text{eff} \\ &= \frac{\hat{U}\cdot\hat{I}}{\sqrt{2}\cdot\sqrt{2}} = \frac{\hat{U} \cdot \hat{I}}{2} \\ &= \frac{U_\text{eff}^2}{R} = \left(\frac{\hat{U}}{\sqrt{2}}\right)^2 \cdot \frac{1}{R} = \frac{\hat{U}^2}{2 \cdot R} \\ &= I_\text{eff}^2 \cdot R = \left(\frac{\hat{I}}{\sqrt{2}}\right)^2 \cdot R = \frac{\hat{I}^2\cdot R}{2} \end{split}$

La seguente domanda può essere risolta molto facilmente con queste considerazioni ($I_\mathrm{max}$ è solo un'altra designazione per $\hat{I}$):

[question:AB301]

Nel campo del radioamatore abbiamo a che fare con tensioni di diverse frequenze (ad esempio kilohertz o gigahertz) e forme d'onda (tensione rettangolare, tensione sinusoidale, tensione continua). Queste possono anche essere distorte e non presentarsi, ad esempio, come una pura tensione sinusoidale. Queste diverse tensioni generano correnti elettriche diverse in un circuito. In linea di principio, sarebbero necessari diversi dispositivi per poter misurare questa gamma di correnti elettriche con una ragionevole precisione di misurazione.

Nel campo del radioamatore si utilizza quindi spesso un cosiddetto *convertitore termico*.
Si sfrutta il fatto che il flusso di corrente riscalda il filo conduttore (cfr. resistenza dei fili). Più corrente scorre, più caldo diventa il filo. Il riscaldamento è quindi proporzionale al quadrato dell'intensità di corrente. Il convertitore termico misura questo riscaldamento e lo indica come intensità di corrente. Da notare che con questo metodo di misurazione otteniamo il *valore efficace* dell'intensità di corrente. Il vantaggio è che l'intensità di corrente può essere determinata quasi *indipendentemente* dalla forma d'onda o dalla frequenza. Il convertitore termico può quindi coprire un'ampia gamma di segnali.

[question:AI105]
