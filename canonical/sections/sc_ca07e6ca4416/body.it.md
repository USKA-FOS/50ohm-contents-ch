Un anello ad aggancio di fase (PLL) può, ad esempio, sincronizzare un VCO variabile e potenzialmente instabile con un oscillatore di riferimento stabile (G). A tal fine, confronta le fasi dei due segnali e regola il VCO in modo da ottenere una frequenza di uscita stabile. Nella radioamatorialità, i PLL sono utilizzati principalmente per la generazione stabile e precisa della frequenza nei trasmettitori e nei ricevitori, ad esempio per la selezione del canale, la generazione di frequenze di miscelazione e la sincronizzazione degli oscillatori.

Un PLL è costituito essenzialmente dai seguenti componenti:

* *Comparatore di fase*: Confronta le fasi dei segnali provenienti dal VCO e dall'oscillatore di riferimento.
* *Filtro passa-basso*: Converte gli impulsi generati dal comparatore di fase in una tensione continua.
* *VCO*: Genera il segnale di uscita, la cui frequenza è controllata dalla tensione continua fornita dal filtro passa-basso.

[question:AD701]

Facoltativamente, il PLL può essere integrato con un *divisore di frequenza* per sincronizzare la frequenza del VCO su multipli della frequenza di riferimento.

<margin>
[picture:45:a_oszillator_pll:Rappresentazione di un anello ad aggancio di fase (PLL)]  
</margin>

---

Il comparatore di fase misura la differenza di fase tra i segnali del VCO ($f_\mathrm{out}$) e dell'oscillatore di riferimento ($f_\mathrm{ref}$). In caso di deviazione di fase, emette impulsi corrispondenti all'errore. Questi impulsi vengono filtrati dal filtro passa-basso e convertiti in una tensione continua proporzionale. La tensione continua generata funge da segnale di comando per il VCO, che regola di conseguenza la sua frequenza, riducendo gradualmente la differenza di fase a zero. Quando si raggiunge questo stato, si dice che il PLL è «agganciato» (locked), cioè in uno *stato stabile*. Nello stato stabile, la frequenza e la fase dei due segnali al comparatore di fase sono identiche. Vale la relazione:

$f_\mathrm{ref}=\frac{f_\mathrm{out}}{n}$

La frequenza di uscita è stabile e corrisponde essenzialmente alla frequenza di riferimento o a un suo multiplo (a seconda del rapporto di divisione scelto per il divisore di frequenza).

Il principio di funzionamento è illustrato da un semplice esempio basato sulla figura [ref:a_oszillator_pll]: L'oscillatore di riferimento fornisce al punto A una frequenza di $f_\mathrm{ref}=\qty{10}{\mega\hertz}$. La frequenza di uscita del VCO viene divisa al punto C dal divisore di frequenza con un rapporto di divisione $n=100$. Se il PLL è agganciato, cioè nello *stato stabile*, le frequenze nei punti A e B sono uguali. Ne consegue per la frequenza di uscita:

$f_\mathrm{out}=n\cdot f_\mathrm{ref}=100\cdot\qty{10}{\mega\hertz}=\qty{1}{\giga\hertz}$

Il VCO genera quindi una frequenza di $\qty{1}{\giga\hertz}$, che viene divisa dal divisore di frequenza a $\qty{10}{\mega\hertz}$ e confrontata con la frequenza di riferimento.

<indepth>
Un PLL può essere realizzato in modo analogico, digitale o come combinazione di entrambe le tecniche. Negli apparecchi radio, si combinano spesso comparatori di fase digitali e divisori di frequenza con un filtro di anello analogico e un VCO.
</indepth>

[question:AD702]

La precisione e la stabilità della frequenza di uscita del PLL dipendono principalmente dalla qualità dell'oscillatore di riferimento, che di solito è un oscillatore a quarzo.

[question:AD705]

Un PLL può essere sintonizzato su diverse frequenze tramite il divisore di frequenza. Ciò rende possibile generare la frequenza di uscita come un multiplo intero della frequenza di riferimento. L'intervallo di frequenza selezionabile più piccolo corrisponde alla frequenza dell'oscillatore di riferimento, poiché la divisione può avvenire solo in passi interi. In un apparecchio radio FM con una griglia di canali di $\qty{12,5}{\kilo\hertz}$, può quindi essere utilizzata una frequenza di confronto di $\qty{12,5}{\kilo\hertz}$. Se il rapporto di divisione $n$ viene aumentato o diminuito di uno, la frequenza di uscita cambia di conseguenza di $\qty{12,5}{\kilo\hertz}$. In questo modo, il PLL può essere sintonizzato sui singoli canali radio.

[question:AD703]

Per raggiungere una determinata frequenza di uscita con una data frequenza di riferimento, il rapporto di divisione $n$ viene scelto in modo che agli ingressi del comparatore di fase sia presente la stessa frequenza. Ciò permette di calcolare il rapporto di divisione necessario per la frequenza di uscita desiderata.

[question:AD704]