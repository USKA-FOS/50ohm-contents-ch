Nelle sezioni [sec:swr] e [sec:swr_2] abbiamo imparato il ROS e le formule corrispondenti per la potenza incidente e riflessa. In molti casi si può semplicemente indicare il rapporto d’onda stazionaria se si conosce l'impedenza di alimentazione di un'antenna. Finché un'antenna (o carico fittizio) non si comporta né in modo induttivo né capacitivo, cioè rappresenta una pura resistenza attiva ($R_a$), il rapporto d’onda stazionaria risulta dal rapporto tra la resistenza di carico e l'impedenza caratteristica della linea, scegliendo numeratore e denominatore in modo da ottenere un ROS maggiore o uguale a uno.

La figura [ref:a_swr] mostra la distribuzione di tensione di un'onda stazionaria su una linea. In certi punti la tensione raggiunge un massimo $U_\mathrm{max}$, in altri un minimo $U_\mathrm{min}$. La distanza tra due massimi di tensione adiacenti o due minimi di tensione adiacenti è in ciascun caso $\frac{\lambda}{2}$. Dal rapporto tra tensione massima e minima si può determinare anche il rapporto d’onda stazionaria.

Matematicamente ciò significa:

$s = \frac{U_\mathrm{max}}{U_\mathrm{min}} = \begin{cases} \dfrac{R_a}{Z}, & \text{per } R_a > Z, \\[6pt] 1, & \text{per } R_a = Z, \\[6pt] \dfrac{Z}{R_a}, & \text{per } R_a < Z. \end{cases}$

<margin>
[picture:978:a_swr:Onda stazionaria]
</margin>

<webonly>
[include:applet_stehwelle]
</webonly>

---
Un'antenna con un'impedenza di alimentazione di $\qty{100}{\ohm}$ causa, se alimentata con un cavo da $\qty{50}{\ohm}$, un rapporto d’onda stazionaria di $\num{2}$, poiché l'impedenza di alimentazione è il doppio. Un'antenna con un'impedenza di alimentazione di $\qty{10}{\ohm}$ avrebbe un rapporto d’onda stazionaria di $\num{5}$, poiché l'impedenza caratteristica della linea è cinque volte maggiore.

Per rispondere alla domanda seguente dobbiamo inoltre ricordare che la resistenza di un dipolo ripiegato è di circa $\qtyrange{240}{300}{\ohm}$.

[question:AG405]
[question:AI403]

Un effetto ingannevole è l'influenza dell'attenuazione della linea sul rapporto d’onda stazionaria. Più perdite presenta una linea, più piccolo (cioè «migliore») può risultare il rapporto d’onda stazionaria su quella linea. Ciò accade perché una linea con perdite riduce sia la potenza incidente che quella riflessa. Anche se alla fine di una linea non è collegata alcuna antenna (circuito aperto o cortocircuito), e lì viene riflesso il $\qty{100}{\percent}$ dell'energia, cioè il rapporto d’onda stazionaria è lì $\infty$, all'altro capo si può misurare un rapporto d’onda stazionaria significativamente migliore. Se ad esempio in direzione di andata si perde metà della potenza e in direzione di ritorno si perde nuovamente metà, l'energia si riduce a un quarto ($\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$). Di conseguenza, un misuratore di ROS sul lato trasmittente del cavo indica un rapporto d’onda stazionaria di $\num{3}$, che corrisponde a $\qty{25}{\percent}$ di potenza riflessa, sebbene alla fine venga riflesso il $\qty{100}{\percent}$ – tuttavia al misuratore di ROS arriva solo il $\qty{25}{\percent}$.

[question:AG402]
[question:AG403]

Con un'attenuazione di linea di $\qty{5}{\dB}$ e una riflessione completa alla fine del cavo, ad esempio a causa di un'antenna scollegata, misuriamo addirittura un ROS sorprendentemente buono, sebbene non sia collegata alcuna antenna! Possiamo calcolarlo come segue:

$s = \frac{\sqrt{P_\mathrm{v}}+\sqrt{P_\mathrm{r}}}{\sqrt{P_\mathrm{v}}-\sqrt{P_\mathrm{r}}}$

Ciò permette di calcolare la domanda seguente, purché si tenga presente che l'onda riflessa misurata ha solo un decimo dell'energia dell'onda incidente: $\qty{5}{\dB}$ di attenuazione in direzione di andata e $\qty{5}{\dB}$ di attenuazione in direzione di ritorno, corrispondenti a $\qty{10}{\dB}$ di attenuazione totale. In questo caso $P_\mathrm{r}$ è quindi solo un decimo di $P_\mathrm{v}$.

[question:AG404]
