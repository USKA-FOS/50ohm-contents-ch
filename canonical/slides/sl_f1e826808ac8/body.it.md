## Demodulazione dei segnali

* La demodulazione converte un segnale RF modulato in un segnale BF udibile  
* A seconda del tipo di modulazione utilizzata, viene scelto un metodo di demodulazione appropriato  
* Obiettivo: ripristino del segnale BF originale

---
### Demodulazione AM

<left>
[picture:141:demodulator_huellkurvendemodulator_am:Rivelatore a inviluppo per la demodulazione di segnali AM]
</left>
<right>
* I segnali AM vengono elaborati con un rivelatore a inviluppo  
* Il segnale RF viene selezionato tramite un circuito oscillante e raddrizzato  
* Il condensatore si carica $\rightarrow$ la resistenza si scarica con una costante di tempo definita
</right>

---

[question:AD501]

--- style="font-size: 0.7em;"
### Segnale al punto X

<left>
[picture:607:demodulator_huellkurvendemodulator_am_2:Rivelatore a inviluppo con segnale di ingresso IF]

[picture:146:demodulator_huellkurvendemodulator_am_abbx:Segnale demodulato al punto X]
</left>
<right>
* Collegamento X: tensione di picco raddrizzata  
* Leggero calo della tensione dovuto alla scarica in parallelo  
* L'inviluppo corrisponde al segnale BF modulato, sovrapposto a un segnale a dente di sega  
* La filtrazione successiva rimuove la componente della portante
</right>

---

[question:AD502]

--- style="font-size: 0.75em;"
### Demodulazione FM

<left>
[picture:841:demodulator_flankendiskriminator:Circuito oscillante come discriminatore di flanco]

[picture:149:demodulator_flankendiskriminator_schaltung:Discriminatore di flanco per FM]
</left>
<right>
* Demodulazione FM tramite discriminatore di flanco  
* Il segnale dalla frequenza intermedia entra in un circuito oscillante  
* Circuito oscillante: frequenza di risonanza $f_\text{res}$ leggermente spostata rispetto a $f_\text{IF}$
* Le variazioni di frequenza vengono convertite in variazioni di ampiezza  
* Un demodulatore AM a valle fornisce il segnale BF
</right>

---

[question:AD504]

---

### Demodulazione FM tramite PLL  

<left>
[picture:77:a_fm_demodulation_pll:Schema a blocchi di una demodulazione FM tramite PLL]
</left>
<right>
* La PLL utilizza un oscillatore controllato in tensione (VCO) che segue il segnale di ingresso  
* La tensione di controllo corrisponde al segnale BF modulato
* Prelievo del segnale per l'ulteriore elaborazione BF
</right>

---

[question:AD505]

---
### Demodulazione SSB

* Demodulazione SSB tramite rivelatore a prodotto  
* Un mixer ad anello miscela la frequenza intermedia (IF) con un Beat Frequency Oscillator (BFO)  
* Uno dei prodotti di miscelazione è il segnale BF desiderato  
* Il BFO deve essere sintonizzato esattamente sulla portante soppressa

---

[question:AD506]

