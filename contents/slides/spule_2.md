<left>
[photo:267:a_U_eilt_vor:Sfasamento tra tensione e corrente in una bobina]
</left>
<right>
* Sfasamento di $\qty{90}{\degree}$
* La tensione è in anticipo sulla corrente
</right>
<note>
Ricorda: Nelle induttanze, le correnti sono in ritardo -oppure- induttanzaaa, corrente in ritardooo!
</note>

---
[question:AC201]

---
### Potenza attiva

<left>
[picture:944:a_Blindleistung Spule:Il prodotto di $U \cdot I$ dà la curva di potenza verde]
</left>
<right>
* La curva di potenza verde è il prodotto di corrente e tensione
* La potenza oscilla simmetricamente attorno alla linea zero e si compensa
* *Potenza reattiva* su una *reattanza*
</right>

---

* Una reattanza non assorbe energia attiva
* Una bobina ideale non si scalda
* Tuttavia una bobina è costituita da filo e quindi ha perdite ohmiche
* Inoltre agisce l'effetto pelle

---
[question:AC202]

--- style="font-size: smaller;"
### Reattanza induttiva $X_{\textrm{L}}$

Una bobina collegata a tensione alternata inverte continuamente il campo magnetico $\rightarrow$ impedenza / reattanza induttiva

1. Se la frequenza della tensione alternata su una bobina viene aumentata, allora scorre meno corrente; ciò significa che la reattanza induttiva è diventata maggiore.
2. Se l'induttanza della bobina viene aumentata, allora anche la corrente diminuisce, cioè la reattanza diventa maggiore.

<fragment>
$|X_{\textrm{L}}| = \omega \cdot L = 2\pi \cdot f \cdot L$
</fragment>

---
[question:AC203]
---
[question:AC204]
---
#### Procedimento di soluzione
* dato: $L = \qty{3}{\micro\henry}$
* dato: $f = \qty{100}{\mega\hertz}$
* richiesto: $X_{\textrm{L}}$

<fragment>
$\begin{split} |X_{\textrm{L}}| &= \omega \cdot L = 2\pi \cdot f \cdot L\\ &= 2\pi \cdot \qty{100}{\mega\hertz} \cdot \qty{3}{\micro\henry}\\ &\approx \qty{1885}{\ohm} \end{split}$
</fragment>

---
### Aumento dell'induttanza
<left>
Bobina cilindrica
<fragment>
$L = \dfrac{\mu_0 \cdot \mu_r \cdot N^2 \cdot A_S}{l}$
</fragment>

* Aumentare il numero di spire $N$
* Accorciare la lunghezza della bobina $l$
* Aumentare l'area della sezione trasversale $A_S$ della bobina

</left>
<right>
Bobina su nucleo toroidale
<fragment>
$L = N^2 \cdot A_{\textrm{L}}$
</fragment>
  
* Aumentare il numero di spire $N$
* Utilizzare un materiale magneticamente più conduttivo (con costante di induttanza $A_{\textrm{L}}$ maggiore) come nucleo

</right>

<note>
Per questo si utilizzano nuclei (toroidali)
</note>
---
[question:AC211]

---
[question:AC205]
---
#### Procedimento di soluzione
* dato: $N = 14$
* dato: $A_{\textrm{L}} = \qty{1,5}{\nano\henry}$
* richiesto: $L$

<fragment>
$\begin{split} L &= N^2 \cdot A_{\textrm{L}}\\ &= 14^2 \cdot \qty{1,5}{\nano\henry}\\ &= \qty{0,294}{\micro\henry} \end{split}$
</fragment>

---
[question:AC206]
---
#### Procedimento di soluzione
* dato: $N = 300$
* dato: $A_{\textrm{L}} = \qty{1250}{\nano\henry}$
* richiesto: $L$

<fragment>
$\begin{split} L &= N^2 \cdot A_{\textrm{L}}\\ &= 300^2 \cdot \qty{1250}{\nano\henry}\\ &= \qty{112,5}{\milli\henry} \end{split}$
</fragment>

---
[question:AC207]
---
#### Procedimento di soluzione
* dato: $L = \qty{2}{\milli\henry}$
* dato: $A_{\textrm{L}} = \qty{250}{\nano\henry}$
* richiesto: $N$

<fragment>
$\begin{split} L &= N^2 \cdot A_{\textrm{L}}\\ N &= \sqrt{\frac{L}{A_{\textrm{L}}}} = \sqrt{\frac{\qty{2}{\milli\henry}}{\qty{250}{\nano\henry}}} \\ &= 89\,\text{spire} \end{split}$
</fragment>

---
[question:AC208]
---
#### Procedimento di soluzione
* dato: $L = \qty{12}{\micro\henry}$
* dato: $A_{\textrm{L}} = \qty{30}{\nano\henry}$
* richiesto: $N$

<fragment>
$\begin{split} L &= N^2 \cdot A_{\textrm{L}}\\ N &= \sqrt{\frac{L}{A_{\textrm{L}}}} = \sqrt{\frac{\qty{12}{\micro\henry}}{\qty{30}{\nano\henry}}} \\ &= 20\,\text{spire} \end{split}$
</fragment>

---
### Perdite nelle bobine

* Fattore di perdita $\tan(\delta) = \frac{R}{X_L}$
* Perdite nel conduttore

---
[question:AC209]

---
### Impedenza

* Collegamento in serie di reattanza e resistenza attiva $\rightarrow$ impedenza $Z$
* Si manifesta solo con tensione alternata
* Non può essere misurata con un ohmmetro
* Bobina nella tecnica radio $\rightarrow$ *impedenza*
* Impedenza dell'antenna, impedenza di ingresso e di uscita, adattatore di impedenza, …
* Impedenza $Z$ in $\unit{\ohm}$

---
<left>
[picture:1067:a_impedanzdreieck:Impedenza $Z$ come somma geometrica di $R$ e $X$]
  
$Z = \sqrt{R^2 + X^2}$
</left>
<right>
* Resistenza attiva $R$
* Reattanza $X_{\textrm{L}}$
* L'impedenza si calcola tramite il teorema di Pitagora
</right>

---
[question:AA101]

---
### Schermatura di campi magnetici

<left>
* Per la schermatura: un contenitore di materiale buon conduttore.
* Esempio: schermo a coppa in acciaio o ferro.
* Nucleo in ferrite regolabile per modificare l'induttanza.
</left>
<right>
[photo:333:a_abschirmbecher:Esempio di bobine con schermo a coppa per la schermatura di campi magnetici]
</right>


---
[question:AC210]
