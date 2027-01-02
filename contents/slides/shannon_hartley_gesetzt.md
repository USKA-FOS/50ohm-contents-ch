--- style="font-size: 0.8em;"

## Legge di Shannon-Hartley

* La velocità di trasmissione dati raggiungibile dipende dalla larghezza di banda utilizzabile e dal rapporto segnale / rumore.
* Da queste due grandezze, con la legge di Shannon-Hartley, si può calcolare la velocità di trasmissione dati massima teoricamente raggiungibile per un canale di trasmissione:

$C=B \cdot \log_2 \left(1+{\dfrac{P_\text{S}}{P_\text{N}}}\right) \unit{\bit\per\second}$

---

## Aiuto mnemonico: SNR di 0 dB

* Un valore facile da ricordare si ottiene con un rapporto segnale / rumore di $\qty{0}{\dB}$.
* Qui la larghezza di banda in hertz corrisponde esattamente alla velocità di trasmissione dati massima raggiungibile in $\unit{\bit\per\second}$.

---
[question:AE416]

---

## Stimare invece di calcolare

* Rapporti segnale / rumore peggiori consentono velocità di trasmissione dati corrispondentemente inferiori, rapporti segnale / rumore migliori consentono velocità di trasmissione dati maggiori.
* Poiché i calcoli per questo sono piuttosto complessi, le domande d'esame sono state formulate in modo che il risultato possa essere facilmente stimato.

---
[question:AE417]
---
#### Procedimento risolutivo

Con un SNR di $\qty{0}{\dB}$, la larghezza di banda in $\unit{\hertz}$ corrisponde esattamente alla velocità di trasmissione dati massima raggiungibile in $\unit{\bit\per\second}$, quindi $\qty{2,7}{\kilo\bit\per\second}$.

---
[question:AE418]
---
#### Procedimento risolutivo

Con un SNR di $\qty{0}{\dB}$, la larghezza di banda in $\unit{\hertz}$ corrisponde esattamente alla velocità di trasmissione dati massima raggiungibile in $\unit{\bit\per\second}$, quindi $\qty{10}{\mega\bit\per\second}$.

---
[question:AE420]
---
#### Procedimento risolutivo

Con un SNR di $\qty{-20}{\dB}$, la velocità di trasmissione dati massima raggiungibile deve essere inferiore a $\qty{2,7}{\kilo\bit\per\second}$. Solo $\qty{39}{\bit\per\second}$ può essere corretto.

---
[question:AE419]
---

#### Procedimento risolutivo

Con un SNR di $\qty{30}{\dB}$, la velocità di trasmissione dati massima raggiungibile deve essere maggiore di $\qty{10}{\mega\bit\per\second}$. Solo $\qty{100}{\mega\bit\per\second}$ può essere corretto.

