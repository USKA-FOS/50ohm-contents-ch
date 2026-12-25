Nella pratica, le velocità di trasmissione dati raggiungibili differiscono notevolmente a seconda della tecnica di trasmissione e delle condizioni radio. WLAN e 5G supportano, in condizioni ottimali, velocità di trasmissione dati fino all'ordine dei gigabit al secondo. FT8, invece, può essere utilizzato anche in condizioni avverse, ma trasmette solo pochi bit al secondo.

La velocità di trasmissione dati raggiungibile dipende dalla larghezza di banda utilizzabile e dal rapporto segnale / rumore ($P_\text{S}/P_\text{N}$). Da queste due grandezze si può calcolare con la legge di Shannon-Hartley la velocità di trasmissione dati massima teoricamente raggiungibile per un canale di trasmissione:

$C=B \cdot \log_2 \left(1+{\dfrac{P_\text{S}}{P_\text{N}}}\right) \unit{\bit\per\secondo}$

[question:AE416]

---

Un valore facile da ricordare si ottiene con un rapporto segnale / rumore di $\qty{0}{\dB}$. Qui la larghezza di banda in $\unit{\hertz}$ corrisponde esattamente alla velocità di trasmissione dati massima raggiungibile in $\unit{\bit\per\secondo}$. Rapporti segnale / rumore peggiori consentono velocità di trasmissione dati corrispondentemente inferiori, rapporti segnale / rumore migliori velocità di trasmissione dati maggiori. Con questo aiuto mnemonico è possibile rispondere rapidamente alle corrispondenti domande d'esame anche senza lunghi calcoli.

<margin>
Se inseriamo per $\frac{P_\text{S}}{P_\text{N}} = \qty{0}{\dB}$, cioè il fattore $\num{1}$, otteniamo:
  
$\begin{split} C&=B \cdot \log_2 \left(1+1\right) \unit{\bit\per\secondo}\\ C&=B \cdot \log_2 \left(2\right) \unit{\bit\per\secondo}\\C &= \qty{B}{\bit\per\secondo}\end{split}$
</margin>

---

Se si vogliono trasmettere significativamente più bit al secondo di quanta larghezza di banda in $\unit{\hertz}$ sia disponibile, il rapporto segnale / rumore richiesto aumenta notevolmente. Quindi, su collegamenti a banda stretta in onde corte, praticamente non si possono ottenere alte velocità di trasmissione dati. Così, HAMNET come rete dati veloce viene generalmente operata nella parte superiore della banda UHF e inferiore della banda SHF, dove sono disponibili larghezze di banda maggiori.

<indepth>
Qui viene considerata solo la potenza di rumore che si trova all'interno della larghezza di banda utilizzata. Alcuni programmi per computer, invece, utilizzano la potenza di rumore di un canale largo $\qty{2,5}{\kilo\hertz}$, anche se il segnale utile effettivo è significativamente più stretto; questa è però un'altra grandezza che non può essere inserita direttamente nella formula della legge di Shannon-Hartley.
</indepth>

Riducendo la velocità di trasmissione dati, invece, è possibile sviluppare tecniche che non solo richiedono una piccola larghezza di banda, ma funzionano anche con un rapporto segnale / rumore estremamente scarso. Esempi di ciò sono le tecniche di trasmissione digitale come WSPR o FT8, che scambiano solo pochi caratteri per unità di tempo. In questo modo, anche in condizioni radio avverse, è almeno possibile trasmettere un breve messaggio.

[question:AE417]
[question:AE418]
[question:AE420]
[question:AE419]

Da notare che la legge di Shannon-Hartley determina solo un limite superiore per la velocità di trasmissione dati raggiungibile. Le velocità di trasmissione dati effettivamente raggiungibili sono sempre inferiori. Solo mediante buone tecniche di correzione degli errori, che impareremo più avanti, ci si può avvicinare a questo limite superiore.
