## Applicazione

<left>
* Un diodo permette il flusso di corrente solo in una direzione
* Nell'altra direzione si comporta come una resistenza elevata
* I diodi sono utilizzati, tra l'altro, per la raddrizzazione della tensione alternata
</left>
<right>
[picture:689:e_led:Diverse LED in diverse forme costruttive e colori]
</right>
<note>
* Abbiamo già conosciuto una forma costruttiva speciale sotto forma di LED
</note>

---
[question:EC501]
---
[question:EC502]
---

## Tensione di soglia

<left>
* Un diodo conduce solo a partire da una certa tensione: tensione di soglia (tensione diretta)
* Il valore dipende dal materiale semiconduttore
</left>
<right>
Valori tipici:

* Germanio: $\qtyrange{0,2}{0,4}{\volt}$
* Silicio: $\qtyrange{0,6}{0,8}{\volt}$
* LED (rosso): $\qtyrange{1,6}{2,2}{\volt}$
* LED (giallo, verde): $\qtyrange{1,9}{2,5}{\volt}$
* LED (blu, bianco): $\qtyrange{2,7}{3,5}{\volt}$
</right>

---
[question:EC503]
---

## Diodo Schottky

* Permette un'alta frequenza di commutazione
* È necessaria solo una tensione di soglia molto bassa, da $\qty{0,4}{\volt}$ a meno di $\qty{0,1}{\volt}$

---
[question:EC504]
---

## Caratteristiche

---
[question:EC506]
---
[question:EC507]
---
[question:EC508]
---
[question:EC505]
---

## Diodo in conduzione

<left>
* Un diodo conduce sempre quando la tensione all'anodo è più positiva della tensione al catodo di un valore pari alla tensione di soglia
* Vale anche per tensioni negative
* All'esame compaiono solo diodi al silicio con una tensione di soglia di $\qty{0,7}{\volt}$
</left>
<right>
[picture:113:e_leitende_siliziumdiode:Tensioni su un diodo al silicio in conduzione]
</right>

---
[question:EC513]
---
[question:EC510]
---
[question:EC509]
---
[question:EC511]
---
[question:EC512]
---

## Applicazione del LED

<left>
* Un LED serve come indicatore luminoso
</left>
<right>
[picture:324:e_led_schaltung:LED con resistenza in serie]
</right>

---
[question:EC514]
---
### Resistenza in serie

<left>
* Poiché il LED stesso ha una resistenza trascurabile, se collegato direttamente a una sorgente di tensione si comporterebbe come un cortocircuito
* Con una resistenza in serie si limita la corrente diretta
</left>
<right>
[picture:324:e_led_schaltung:LED con resistenza in serie]
</right>

---
* Calcolo: $R = \dfrac{U_q - U_{\mathrm{LED}}}{I_D}$
* $U_q$: sorgente di tensione
* $U_{\mathrm{LED}}$: tensione di soglia del LED
* $I_D$: corrente diretta

---
[question:EC515]
---
[question:EC516]
---

## Diodo Zener

<left>
* Normalmente la massima tensione inversa di un diodo è di circa $\qty{1000}{\volt}$
* Nei diodi Zener si verifica una rottura per tensione, a seconda del tipo costruttivo, tra $\qty{3}{\volt}$ e $\qty{100}{\volt}$
* Servono per la stabilizzazione della tensione
</left>
<right>
[picture:560:_e_z_diode:Simbolo di circuito del diodo Zener]
</right>
<note>
* In passato prendeva il nome da Clarence Melvin Zener
* Oggi sono altri gli effetti determinanti, ma il nome diodo Zener è rimasto
</note>

---
### Polarizzazione

<left>
* I diodi Zener vengono utilizzati con una resistenza in serie in polarizzazione inversa
</left>
<right>
[picture:549:e_z_diode_polung:Diodo Zener correttamente utilizzato in polarizzazione inversa]
</right>

---
[question:EC517]
---
[question:EC518]
---
[question:EC519]
---
[question:EC520]
---

### Resistenza in serie

<left>
[picture:753:e_z_diode_spannungsstabilisierung:Diodo Zener per la stabilizzazione della tensione]
</left>
<right>
* $U_Z$ è la tensione a cui il diodo Zener stabilizza la tensione
* $\begin{split} U_V &= U_1 - U_Z = \qty{13,8}{\volt} - \qty{5}{\volt}\\ &= \qty{8,8}{\volt} \end{split}$
* $\begin{split} R_V &= \frac{U_V}{I} = \frac{\qty{8,8}{\volt}}{\qty{30}{\milli\ampere}}\\ &\approx \qty{293}{\ohm} \end{split}$
</right>
---
[question:EC521]
---
[question:EC522]

<note>
* Le correnti attraverso la resistenza in serie si sommano
* Le regole di Kirchhoff non erano ancora state trattate
</note>