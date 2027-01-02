### Principio

* Stabilizzazione di un oscillatore variabile, potenzialmente instabile (ad es. VCO) mediante un oscillatore di riferimento stabile
* Confronto di fase tra i due segnali
* La frequenza di uscita corrisponde alla frequenza di riferimento o a un suo multiplo e rimane stabile

--- style="font-size: 0.7em;"
[picture:45:a_oszillator_pll_pll:Rappresentazione di un anello ad aggancio di fase (PLL)]

* Il *comparatore di fase* confronta le fasi del VCO e dell'oscillatore di riferimento
* Il *filtro passa-basso* converte gli impulsi del comparatore di fase in tensione continua
* Il *VCO* genera la frequenza di uscita in funzione della tensione continua proveniente dal filtro passa-basso
* Il *divisore di frequenza* (opzionale) sincronizza la frequenza del VCO su un multiplo della frequenza di riferimento

<note>
Il comparatore di fase emette impulsi in caso di deviazioni di fase, che vengono livellati dal filtro passa-basso fino a ottenere una tensione continua. La variazione della frequenza del VCO riduce gradualmente la differenza di fase.
</note>

---
[question:AD701]
---
[question:AD702]
---
### Precisione e stabilità

* Dipende dalla qualità dell'oscillatore di riferimento
* Spesso un oscillatore a quarzo

---
[question:AD705]
---
### Divisione di frequenza e sintonizzabilità

* Il divisore di frequenza consente di impostare il PLL su diverse frequenze
* La frequenza di uscita è un multiplo intero della frequenza di riferimento
* Il passo di frequenza selezionabile più piccolo corrisponde alla frequenza di riferimento

---
[question:AD703]
---
[question:AD704]
--- style="font-size: 0.7em;"
#### Procedimento di soluzione
* dato: $f_\text{Osc} = \qty{12,5}{\kilo\hertz}$
* dato: $f_\text{Out,low} = \qty{12,000}{\mega\hertz}$
* dato: $f_\text{Out,high} = \qty{14,000}{\mega\hertz}$
* richiesto: $n$

<fragment>
Per $f_\text{Out,low} = \qty{12,000}{\mega\hertz}$:
$n = \frac{f_\text{Out,low}}{f_\text{Osc}} = \frac{\qty{12,000}{\mega\hertz}}{\qty{12,5}{\kilo\hertz}} = 960$
</fragment>
<fragment>
Per $f_\text{Out,high} = \qty{14,000}{\mega\hertz}$:
$n = \frac{f_\text{Out,high}}{f_\text{Osc}} = \frac{\qty{14,000}{\mega\hertz}}{\qty{12,5}{\kilo\hertz}} = 1120$
</fragment>