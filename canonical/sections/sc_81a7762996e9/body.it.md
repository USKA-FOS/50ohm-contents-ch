La frequenza di un oscillatore dipende sempre dalla temperatura ambiente, poiché le caratteristiche dei componenti utilizzati cambiano con la temperatura. Per transistor e diodi, ciò riguarda ad esempio il fattore di amplificazione, la tensione di soglia e le capacità. Anche i componenti passivi come condensatori, resistenze e in particolare i cristalli di quarzo presentano proprietà elettriche dipendenti dalla temperatura.

Per mantenere la frequenza di un oscillatore il più stabile possibile, esso dovrebbe essere termicamente schermato il meglio possibile all'interno dell'apparecchio da altre fonti di calore e freddo. Ciò può avvenire, ad esempio, attraverso una distanza il più ampia possibile da fonti di calore e freddo interne ed esterne e da correnti d'aria. Inoltre, è preferibile un oscillatore a quarzo rispetto a un oscillatore RC, LC o VCO, poiché grazie all'elevato fattore di qualità del quarzo offre una stabilità di frequenza significativamente maggiore.

[question:AF215]

Esistono vari tipi di oscillatori a quarzo che differiscono nella loro stabilità di frequenza:

* L'oscillatore a quarzo più semplice (cfr. figura [ref:a_xo]) è denominato *XO*, abbreviazione di Crystal Oscillator.
* Un *TCXO* (Temperature Compensated Crystal Oscillator) compensa le influenze della temperatura tramite componenti aggiuntivi nel circuito oscillatore, in modo che i loro effetti dipendenti dalla temperatura si compensino ampiamente a vicenda all'interno dell'intervallo di temperatura operativo usuale.
* Un *OCXO* (Oven-Controlled Crystal Oscillator) stabilizza la temperatura dell'oscillatore a quarzo utilizzando un riscaldatore regolato. A tal fine, l'oscillatore si trova in un alloggiamento termicamente isolato che lo protegge ampiamente da influenze esterne di calore e freddo. Tra i tipi di oscillatore menzionati, l'OCXO offre la più alta stabilità di frequenza.

<margin>
[photo:333:a_xo:Oscillatore a quarzo XO con $\qty{433,75}{\mega\hertz}$]
[photo:337:a_ocxo:Oscillatore a quarzo OCXO con $\qty{10}{\mega\hertz}$]
</margin>

[question:AD602]
[question:AD603]
[question:AD605]

In particolare durante l'operazione su alte frequenze, la stabilità di frequenza dell'oscillatore di riferimento di trasmettitori-ricevitori, transverter e convertitori è molto importante quando si utilizzano metodi di trasmissione sensibili alle deviazioni di frequenza. Per raggiungere le alte frequenze di uscita o di ricezione, all'interno dell'apparecchio avviene una moltiplicazione di frequenza dell'oscillatore di riferimento. Ciò fa sì che le deviazioni di frequenza dell'oscillatore di riferimento abbiano un effetto moltiplicativo sulle frequenze di trasmissione o di ricezione, il che può portare a elevate deviazioni di frequenza e instabilità di frequenza (ad esempio, deriva del segnale di trasmissione o di ricezione). Pertanto, ad esempio, sulla banda dei $\qty{3}{\centi\meter}$ o banda dei $\qty{10}{\giga\hertz}$ dovrebbe essere utilizzato almeno un TCXO.

[question:AD604]