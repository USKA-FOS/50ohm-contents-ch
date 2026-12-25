## Decibel

* Indicazione logaritmica di rapporti, in particolare per le potenze
* Rende più semplice lavorare con potenze piccole e grandi
* Amplificazioni e attenuazioni si calcolano più facilmente

---

## Perché i decibel?

[picture:877:e_signalkette:Catena di segnale con tre amplificatori]

[picture:1053:e_signalkette_2:Catena di segnale con due amplificatori e un attenuatore]

--- style="font-size: 0.7em;"
## Livello di potenza

Fattore 10

*Potenza riferita a $\qty{1}{\milli\watt}$*
$p = 10\cdot \log_{10}\left(\frac{P}{\qty{1}{\milli\watt}}\right)\unit{\dBm}$
<fragment>
$\rightarrow\qty{0}{\dBm}$ si ha per $P = \qty{1}{\milli\watt}$
</fragment>

<fragment>
*Potenza riferita a $\qty{1}{\watt}$*
$p = 10\cdot \log_{10}\left(\frac{P}{\qty{1}{\watt}}\right)\unit{\dBW}$
</fragment>
<fragment>
$\rightarrow\qty{0}{\dBW}$ si ha per $P = \qty{1}{\watt}$
</fragment>

---
[question:AD428]
--- style="font-size: 0.8em;"
#### Procedimento risolutivo
* dato: $P_1 = \qty{2,5}{\watt}$ (potenza d’ingresso)
* dato: $P_2 = \qty{38}{\watt}$ (potenza d’uscita)
* richiesto: $g$

<fragment>
$\begin{split} g &= 10\cdot \log_{10}\left(\frac{P_2}{P_1}\right)\,\unit{\dB}\\ &= 10\cdot \log_{10}\left(\frac{\qty{38}{\watt}}{\qty{2,5}{\watt}}\right)\,\unit{\dB}\\ &= 10\cdot \log_{10}(15{,}2)\,\unit{\dB} \approx \qty{11,8}{\dB} \end{split}$
</fragment>

---
[question:AA110]
<note>
Basta sostituire
</note>
---
[question:AA105]

--- style="font-size: 0.7em;"

## Livello di tensione

Fattore $20$

$u = 20\cdot \log_{10}\left(\frac{U}{\qty{0,775}{\volt}}\right)\unit{\dBu}$

<fragment>
*Tensione riferita a $\qty{0,775}{\volt}$*
$\rightarrow\qty{0}{\dBu}$ si ha per $U = \qty{0,775}{\volt}$
</fragment>
<fragment>
*Tensione riferita a $\qty{1}{\volt}$*
$\rightarrow\qty{0}{\dBV}$ si ha per $U = \qty{1}{\volt}$
</fragment>
<fragment>
*Tensione riferita a $\qty{1}{\micro\volt}$*
$\rightarrow\qty{0}{\dBuV}$ si ha per $U = \qty{1}{\micro\volt}$
</fragment>

<note>
I dettagli sul calcolo del fattore 20 sono nel corso online. In breve: nel rapporto di tensione si calcola con i quadrati, che possono essere estratti come fattore davanti al logaritmo.
</note>

---

[question:AD427]

---

#### Procedimento risolutivo
* dato: $U_1 = \qty{1}{\milli\volt}$
* dato: $U_2 = \qty{4}{\milli\volt}$
* richiesto: $g$

<fragment>
$\begin{split} g &= \qty{20\cdot \log_{10}{\left(\frac{U_2}{U_1}\right)}}{\dB}\\ &= \qty{20\cdot \log_{10}{\left(\frac{\qty{4}{\milli\volt}}{\qty{1}{\milli\volt}}\right)}}{\dB} = \qty{12}{\dB} \end{split}$
</fragment>

---

[question:AA111]

---

[question:AA108]

---

### Procedimento risolutivo
* dato: $p = \qty{20}{\dBW}$
* richiesto: $P$

<fragment>
$\begin{split} p &= 10\cdot \log_{10}\left(\frac{P}{\qty{1}{\watt}}\right)\unit{\dBW}\\ \Rightarrow P &= 10^{\frac{p}{10}} \cdot \qty{1}{\watt} = 10^{\frac{\qty{20}{\dBW}}{10}} \cdot \qty{1}{\watt} = \qty{10^2}{\watt} \end{split}$
</fragment>
---
[question:AA107]
---
[question:AA109]
---
### Procedimento risolutivo

$\qty{1}{\watt} = \qty{1000}{\milli\watt}$
$\qty{10}{\dB} = \text{fattore 10}$
$\qty{1000}{\milli\watt} \cdot 10 = \qty{10000}{\milli\watt} = \qty{40}{\dBm}$
---
[question:AA106]
---
## Procedimento risolutivo
* $\qty{16}{\dB} = \qty{10}{\dB} + \qty{6}{\dB} = 10 \cdot 4 = 40$
* $\qty{1}{\watt} \cdot 40 = \qty{40}{\watt}$

<note>
Dalla tabella nella raccolta di formule
</note>

---
[question:AD426]
---
#### Procedimento risolutivo
* dato: $g = \qty{16}{\dB}$
* dato: $P_1 = \qty{1}{\watt}$
* richiesto: $P_2$

<fragment>
$g = \qty{16}{\dB} = \qty{10}{\dB} + \qty{6}{\dB} = 10 \cdot 4 = 40$
</fragment>
<fragment>
$P_2 = P_1 \cdot g = \qty{1}{\watt} \cdot 40 = \qty{40}{\watt}$
</fragment>

---
[question:AA112]
---
### Procedimento risolutivo
* dato: $e = \qty{120}{\dBuV\per\meter}$
* richiesto: $E$

<fragment>
$\begin{split} e &= 20\cdot \log_{10}\left(\frac{E}{\qty{1}{\micro\volt\per\meter}}\right)\unit{\dBuV\per\meter}\\ \Rightarrow E &= 10^{\frac{e}{20}} \cdot \qty{1}{\micro\volt\per\meter}\\ &= 10^{\frac{120}{20}} \cdot \qty{1}{\micro\volt\per\meter} = \qty{1}{\volt\per\meter} \end{split}$
</fragment>
<fragment>
In letteratura si trova spesso: $\qty{120}{\dBuV\per\meter} = \qty{1}{\volt\per\meter}$
</fragment>
