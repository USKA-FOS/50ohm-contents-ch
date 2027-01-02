Un convertitore di tensione è necessario ogni volta che si deve convertire una tensione elettrica in un'altra tensione. In ambito radioamatoriale questo può essere, ad esempio, la generazione di $\qty{5}{\volt}$ per un microcontrollore da un'alimentazione a $\qty{13,8}{\volt}$ o l'alimentazione di un laptop a $\qty{19}{\volt}$ da una batteria a $\qty{12}{\volt}$. Tali circuiti sono chiamati convertitori DC/DC. Se la tensione viene aumentata, si parla di convertitore Step-UP (elevatore), se viene ridotta, di convertitore Step-DOWN (abbassatore).

In ogni conversione di tensione si generano perdite. Pertanto, la potenza erogata è sempre inferiore alla potenza immessa. Il rapporto tra potenza d’uscita e potenza d’ingresso è chiamato rendimento $\eta$:

$ \eta = \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}} $

Per le seguenti domande è necessario applicare la formula della potenza $P = U \cdot I$ per calcolare la potenza d’ingresso e d’uscita. Successivamente si può determinare il rendimento.

[question:AB213]
[question:AB214]

<indepth>
[photo:300:StepUpWandler: Convertitore step-down e step-up (Buck-Boost). Qui impostato come convertitore step-up da $\qty{7,2}{\volt}$ a $\qty{24}{\volt}$]
Questo convertitore Buck-Boost può essere regolato da $\qty{0,5}{\volt}$ a $\qty{25}{\volt}$ in uscita. La potenza massima è di $\qty{25}{\watt}$. Poiché il rendimento è molto elevato, i transistor di commutazione non necessitano di dissipatore. La modalità operativa step-down (Buck Mode) o step-up (Boost Mode) può essere attivata con l'interruttore mini a destra.
</indepth>