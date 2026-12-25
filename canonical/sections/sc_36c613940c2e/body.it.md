Gli oscillatori controllabili in frequenza possono essere realizzati in vari modi. Una possibilità è il cosiddetto *oscillatore controllato in tensione* (VCO, dall'inglese *Voltage Controlled Oscillator*).

[question:AD601]

<margin>
[picture:752:a_vco_schaltung:Circuito VCO con diodo a capacità variabile]
</margin>

---

Per rendere variabile la frequenza dell'oscillatore, si può inserire nel suo circuito oscillante un diodo a capacità variabile, la cui capacità può essere influenzata da una tensione continua (cfr. figura [ref:a_vco_schaltung]). Una variazione di questa tensione continua porta quindi a una corrispondente variazione della frequenza dell’oscillatore. In questo modo l'oscillatore diventa sintonizzabile mediante una tensione di controllo.

Il diodo a capacità variabile viene polarizzato in polarizzazione inversa. Più alta è la tensione inversa del diodo, minore è la sua capacità, determinata dalla dimensione della giunzione (transizione PN). La giunzione si allarga all'aumentare della tensione inversa applicata, riducendo così la capacità e aumentando di conseguenza la frequenza del circuito oscillante secondo la formula di Thomson.

Viceversa, la giunzione del diodo a capacità variabile si riduce al diminuire della tensione inversa applicata, aumentando così la capacità e riducendo quindi la frequenza del circuito oscillante. La tensione inversa può essere generata, ad esempio, da un potenziometro o da un circuito di controllo.

<tip>
Più alta è la tensione sul diodo a capacità variabile, maggiore è la distanza tra le «piastre» ($d$). Consultare la raccolta di formule è sempre consigliabile per comprendere queste catene di effetti.

$C = \varepsilon_0 \cdot \varepsilon_r \cdot \frac{A}{d}$

$f = \frac{1}{2\pi\sqrt{L\cdot C}}$

$U \uparrow \quad\rightarrow\quad C \downarrow \quad\rightarrow\quad f \uparrow$

$U \downarrow \quad\rightarrow\quad C \uparrow \quad\rightarrow\quad f \downarrow$
</tip>

[question:AD218]

Per tutti i circuiti oscillatori, indipendentemente dalla loro realizzazione, vale che retroazioni indesiderate possono portare a instabilità di frequenza. Questo vale sia per i VCO che per i VFO (ad es. con condensatori variabili rotativi) e altri oscillatori.

[question:AD611]