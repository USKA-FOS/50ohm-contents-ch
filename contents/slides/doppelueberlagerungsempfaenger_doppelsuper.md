[picture:810:doppelsuper_blockschaltbild:Schema a blocchi di un supereterodina a doppia conversione]

1. Parte RF con preselezione
2. Primo mixer con VFO
3. Primo amplificatore IF con filtro roofing
4. Secondo mixer con CO

--- data-transition="none"
[picture:810:doppelsuper_blockschaltbild:Schema a blocchi di un supereterodina a doppia conversione]

5. Secondo amplificatore IF con filtro
6. Terzo mixer come rivelatore a prodotto o demodulatore eventualmente con BFO
7. Amplificatore BF

--- data-transition="none"
[picture:810:doppelsuper_blockschaltbild:Schema a blocchi di un supereterodina a doppia conversione]

* Utilizzo di due frequenze intermedie
* Prima IF alta $\rightarrow$ buona soppressione della frequenza immagine
* Seconda IF bassa $\rightarrow$ alta selettività

---
* Dopo la prima IF c'è un filtro d'ingresso prima del secondo mixer
* La frequenza immagine può essere ben soppressa grazie alla grande distanza
* Dopo la seconda IF un filtro con alto fattore di qualità
* Può essere ben realizzato per basse frequenze
* Posizionare IF e frequenza di ricezione desiderata lontane $\rightarrow$ evitare la ricezione diretta dell'IF
* La prima IF dovrebbe essere il doppio della massima frequenza di ricezione

---
[question:AF112]
---
[question:AF113]
---
[question:AF114]
---
### Filtro roofing

* Dopo il primo mixer un filtro stretto (*filtro roofing*)
* Sintonizzato sulla prima IF
* Larghezza di banda almeno grande quanto la massima larghezza di banda di ricezione necessaria

---
[question:AF116]
---
[question:AF209]
---
[question:AF117]
---
### Frequenze degli oscillatori
* Le frequenze degli oscillatori sono rispettivamente sopra o sotto la frequenza d'ingresso desiderata
* Per ogni mixer esistono due possibilità di soluzione

<fragment>
1. $f_\text{OSZ} = f_\text{ZF}\,+\,f_\text{E}$
2. $f_\text{OSZ} = f_\text{ZF}\,-\,f_\text{E}$
</fragment>

---
[question:AF210]
--- style="font-size: smaller;"
#### Procedimento risolutivo
* dato: $f_\text{E} = 3\dots\qty{30}{\mega\hertz}$
* dato: $f_\text{ZF1} = \qty{50}{\mega\hertz}$
* richiesto: $f_\text{OSZ}$

<fragment>
$f_\text{ZF} = |f_\text{E} − f_\text{OSZ}| \Rightarrow f_\text{OSZ} = f_\text{ZF} \pm f_\text{E}$
</fragment>
<fragment>
<left>
1. Soluzione:
$\begin{split}f_\text{OSZ} &= f_\text{ZF} \, + \, f_\text{E}\\ &= \qty{50}{\mega\hertz} \, + \, 3\dots\qty{30}{\mega\hertz}\\ &= 53\dots\qty{80}{\mega\hertz}\end{split}$
</left>
</fragment>
<fragment>
<right>
2. Soluzione:
$\begin{split}f_\text{OSZ} &= f_\text{ZF} \, - \, f_\text{E}\\ &= \qty{50}{\mega\hertz} \, - \, 3\dots\qty{30}{\mega\hertz}\\ &= 47\dots\qty{20}{\mega\hertz}\end{split}$
</right>
</fragment>
---
[question:AF120]
--- style="font-size: smaller;"
### Procedimento risolutivo
<left>
* dato: $f_\text{E} = \qty{3,65}{\mega\hertz}$
* dato: $f_\text{ZF1} = \qty{50}{\mega\hertz}$
</left>
<right>
* dato: $f_\text{ZF2} = \qty{9}{\mega\hertz}$
* dato: $f_\text{NF} = \qty{455}{\kilo\hertz}$
</right>
* richiesto: $f_\text{OSZ}$ per $f_\text{VFO}$, $f_\text{CO1}$, $f_\text{CO2}$

<fragment>
$f_\text{ZF1} = \begin{cases}f_\text{E}\,+\,f_\text{OSZ}\\ f_\text{OSZ}\,-\,f_\text{E}\\ f_\text{E}\,-\,f_\text{OSZ}\end{cases} \Rightarrow f_\text{OSZ} = \begin{cases}f_\text{ZF}\,-\,f_\text{E}\\ f_\text{E}\,+\,f_\text{ZF}\\ f_\text{E}\,-\,f_\text{ZF}\end{cases}$
</fragment>
<fragment>
$\small f_\text{VFO} = \begin{cases}f_\text{ZF1}\,-\,f_\text{E} = \qty{50}{\mega\hertz}\,-\,\qty{3,65}{\mega\hertz} = \qty{46,35}{\mega\hertz}\\ f_\text{E}\,+\,f_\text{ZF1} = \qty{3,65}{\mega\hertz}\,+\,\qty{50}{\mega\hertz} = \qty{53,65}{\mega\hertz}\\ f_\text{E}\,-\,f_\text{ZF1} = \qty{3,65}{\mega\hertz}\,-\,\qty{50}{\mega\hertz} = \cancel{\qty{-46,35}{\mega\hertz}}\end{cases}$
</fragment>
--- style="font-size: smaller;"
<fragment>
$\small f_\text{CO1} = \begin{cases}f_\text{ZF2}\,-\,f_\text{ZF1} = \qty{9}{\mega\hertz}\,-\,\qty{50}{\mega\hertz} = \cancel{\qty{-41}{\mega\hertz}}\\ f_\text{ZF1}\,+\,f_\text{ZF2} = \qty{50}{\mega\hertz}\,+\,\qty{9}{\mega\hertz} = \qty{59}{\mega\hertz}\\ f_\text{ZF1}\,-\,f_\text{ZF2} = \qty{50}{\mega\hertz}\,-\,\qty{9}{\mega\hertz} = \qty{41}{\mega\hertz}\end{cases}$
</fragment>
<fragment>
$\small f_\text{CO2} = \begin{cases}f_\text{NF}\,-\,f_\text{ZF2} = \qty{455}{\kilo\hertz}\,-\,\qty{9}{\mega\hertz} = \cancel{\qty{-8,545}{\mega\hertz}}\\ f_\text{ZF2}\,+\,f_\text{NF} = \qty{9}{\mega\hertz}\,+\,\qty{455}{\kilo\hertz} = \qty{9,455}{\mega\hertz}\\ f_\text{ZF2}\,-\,f_\text{NF} = \qty{9}{\mega\hertz}\,-\,\qty{455}{\kilo\hertz} = \qty{8,545}{\mega\hertz}\end{cases}$
</fragment>
<fragment>
VFO: $\bold{\qty{46,35}{\mega\hertz}} \And \qty{53,65}{\mega\hertz}$, CO1: $\bold{\qty{41}{\mega\hertz}} \And \qty{59}{\mega\hertz}$, CO2: $\qty{8,545}{\mega\hertz} \And \bold{\qty{9,455}{\mega\hertz}}$
</fragment>
---
[question:AF118]
--- style="font-size: smaller;"
#### Procedimento risolutivo
<left>
* dato: $f_\text{E} = \qty{21,1}{\mega\hertz}$
* dato: $f_\text{ZF1} = \qty{9}{\mega\hertz}$
</left>
<right>
* dato: $f_\text{ZF2} = \qty{460}{\kilo\hertz}$
</right>
* richiesto: $f_\text{VFO} \gt f_\text{E}$, $f_\text{CO} \lt f_\text{ZF1}$ (CO = XO nella domanda)

<fragment>
$f_\text{ZF} = \begin{cases}f_\text{OSZ}\,-\,f_\text{E}\\ f_\text{E}\,-\,f_\text{OSZ}\end{cases} \Rightarrow f_\text{OSZ} = \begin{cases}f_\text{E}\,+\,f_\text{ZF}\\ f_\text{E}\,-\,f_\text{ZF}\end{cases}$
</fragment>
<fragment>
$f_\text{VFO} = f_\text{E}\,+\,f_\text{ZF1} = \qty{21,1}{\mega\hertz}\,+\,\qty{9}{\mega\hertz} = \qty{30,1}{\mega\hertz}$
</fragment>
<fragment>
$f_\text{CO} = f_\text{ZF1}\,-\,f_\text{ZF2} = \qty{9}{\mega\hertz}\,-\,\qty{460}{\kilo\hertz} = \qty{8,54}{\mega\hertz}$
</fragment>

---
[question:AF119]
--- style="font-size: smaller;"
#### Procedimento risolutivo
<left>
* dato: $f_\text{E} = \qty{28}{\mega\hertz}$
* dato: $f_\text{ZF1} = \qty{10,7}{\mega\hertz}$
</left>
<right>
* dato: $f_\text{ZF2} = \qty{460}{\kilo\hertz}$
</right>
* richiesto: $f_\text{VFO} \gt f_\text{E}$, $f_\text{CO} \gt f_\text{ZF1}$ (CO = XO nella domanda)

<fragment>
$f_\text{ZF} = \begin{cases}f_\text{OSZ}\,-\,f_\text{E}\\ f_\text{E}\,-\,f_\text{OSZ}\end{cases} \Rightarrow f_\text{OSZ} = \begin{cases}f_\text{E}\,+\,f_\text{ZF}\\ f_\text{E}\,-\,f_\text{ZF}\end{cases}$
</fragment>
<fragment>
$f_\text{VFO} = f_\text{E}\,+\,f_\text{ZF1} = \qty{28}{\mega\hertz}\,+\,\qty{10,7}{\mega\hertz} = \qty{38,70}{\mega\hertz}$
</fragment>
<fragment>
$f_\text{CO} = f_\text{ZF1}\,+\,f_\text{ZF2} = \qty{10,7}{\mega\hertz}\,+\,\qty{460}{\kilo\hertz} = \qty{11,16}{\mega\hertz}$
</fragment>
