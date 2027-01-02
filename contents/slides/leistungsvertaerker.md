## Amplificatore di potenza HF

* Amplificano il segnale HF proveniente dagli stadi precedenti
* Obiettivo: raggiungere la potenza d’uscita desiderata
* Due tipi: amplificatori HF a banda larga e amplificatori HF selettivi

---
### Amplificatori HF a banda larga

<left>
[picture:491:a_verstaerker_breitband_gegentaktverstaerker:Amplificatore push-pull a banda larga]
</left>
<right>
* Guadagno uniforme su un'ampia banda di frequenza (ad es. $\qtyrange{1}{30}{\mega\hertz}$)
* Riconoscibili dai trasformatori di accoppiamento a banda larga
* Nessun circuito oscillante con condensatori in parallelo o in serie
</right>

---
[question:AF412]

---
### Amplificatori HF selettivi


<left>
[picture:778:a_verstaerker_selektiver_hf_verstaerker:Amplificatore HF selettivo]
</left>
<right>
* Massimo guadagno solo in un intervallo ristretto (ad es. una banda amatoriale)
* Progettazione selettiva in frequenza
* Utilizzo di circuiti oscillanti in serie o in parallelo nel percorso del segnale HF
</right>

---
[question:AF408]

---
# Amplificatori multistadio


<left>
[picture:764:a_verstaerker_zweistufiger_breitband_hf_verstaerker:Amplificatore HF a banda larga a due stadi]
</left>
<right>
* Gli amplificatori possono essere realizzati a più stadi collegando in cascata singoli stadi
</right>

---
[question:AF413]

---
## Adattamento d’impedenza tra stadi amplificatori

* Necessario per il guadagno massimo, la minima distorsione e il rendimento ottimale
* Previene riflessioni e non linearità

---
### Metodi di adattamento d’impedenza

* Adattamento a banda larga mediante trasformatore con rapporto di trasformazione adeguato
* Adattamento selettivo in frequenza mediante circuito oscillante a presa centrale

---

[picture:765:a_anpassung_breitbandige_anpassung:Adattamento a banda larga tra due stadi mediante trasformatore con rapporto di trasformazione adeguato]

---
[question:AF414]

---

[picture:786:a_anpassung_mosfet:Adattamento d’ingresso e d’uscita a banda larga per MOSFET a bassa impedenza mediante trasformatori]

---
[question:AF417]

---

[picture:779:a_anpassung_induktiver_spannungsteiler:Adattamento selettivo in frequenza con bobina come partitore di tensione induttivo]

---
[question:AF409]

---

[picture:780:a_anpassung_kapazitiver_spannungsteiler:Adattamento selettivo in frequenza con condensatore come partitore di tensione capacitivo]


---
[question:AF410]

---

[picture:768:a_anpassung_eingang_schwingkreis:Circuito oscillante con condensatori variabili per l’adattamento dell’impedenza di ingresso]

---
[question:AF407]

---

[picture:769:a_anpassung_ausgang_schwingkreis:Circuito oscillante con condensatori variabili per l’adattamento dell’impedenza di uscita]

---
[question:AF406]

---
### Filtro Pi per l’adattamento d’impedenza

* Adatta le impedenze di ingresso e uscita mediante il rapporto delle capacità
* La bobina definisce, insieme alle capacità, la frequenza di progetto
* Il carattere di filtro passa-basso sopprime le armoniche

---
[question:AF405]

---
### Circuito LC dopo l’amplificatore di potenza HF

* Serve per l’adattamento d’impedenza e contemporaneamente per la soppressione delle armoniche

---
[question:AF404]

---
## Rendimento di un amplificatore di potenza HF

* Rapporto tra la potenza d’uscita HF erogata e la potenza di alimentazione in corrente continua fornita

---
[question:AF401]

---
## Tensione di polarizzazione (BIAS) negli amplificatori di potenza

<left>
[picture:786:a_verstaerker_bias_arbeitspunkt:Regolazione del punto di lavoro in un amplificatore mediante un potenziometro]
</left>
<right>
* Regolazione della tensione di servizio mediante partitore di tensione
* Regolazione fine mediante potenziometro di taratura
* Considerazione in corrente continua: ignorare i condensatori, considerare le bobine come cortocircuito
</right>

---
[question:AF420]

---
[question:AF423]

---
[question:AF424]

---
### Calcolo della tensione di polarizzazione (BIAS)

* Applicazione della legge di Ohm
* Considerazione di collegamenti in parallelo e in serie delle resistenze
* I terminali di gate dei transistor sono capacitivi e trascurabili nell’analisi in corrente continua

---
[question:AF421]

--- style="font-size: smaller;"
#### Procedimento di soluzione
<left>
* dato: $U_Z = \qty{6,2}{\volt}$
* dato: $R_2 = \qty{270}{\ohm}$
* dato: $R_3 = \qty{220}{\ohm}$
</left>
<right>
* dato: $R_4 = \qty{6,8}{\kilo\ohm}$
* dato: $R_6 = \qty{150}{\ohm}$
* richiesto: $U_{GS}$
</right>

<left>
<fragment>
$\begin{split}R_E &= \frac{(R_3+R_6) \cdot R_4}{(R_3 + R_6) + R_4}\\ &= \frac{(\qty{220}{\ohm} + \qty{150}{\ohm}) \cdot \qty{6,8}{\kilo\ohm}}{\qty{220}{\ohm} + \qty{150}{\ohm} + \qty{6,8}{\kilo\ohm}}\\ &= \frac{2,516 \cdot 10^{6}\,\unit{\ohm\squared}}{\qty{7170}{\ohm}}\\ &= \qty{351}{\ohm}\end{split}$
</fragment>
</left>
<right>
<fragment>
$\begin{split}\frac{U_Z}{U_{GS}} &= \frac{R_2 + R_E}{R_E}\\ \Rightarrow \frac{\qty{6,2}{\volt}}{U_{GS}} &= \frac{\qty{270}{\ohm}+\qty{351}{\ohm}}{\qty{351}{\ohm}}\\ &= 1,77\\ \Rightarrow U_{GS} &= \frac{\qty{6,2}{\volt}}{1,77}\\ &= \qty{3,50}{\volt}\end{split}$
</fragment>
</right>

---
## Disaccoppiamento HF della tensione di servizio

* Previene retroazioni tra stadi amplificatori (ad es. tendenza all’oscillazione)
* Realizzazione mediante induttanze collegate in serie e condensatori di blocco
* Carattere di filtro passa-basso: la tensione continua rimane, l’HF viene bloccata

---

[picture:781:a_entkopplung_drossel:Bobina d’arresto per il disaccoppiamento dell’HF dalla tensione di servizio]

---
[question:AF411]

---
[question:AF422]

---

[picture:786:a_entkopplung_abblock_kondensatoren:Condensatori di blocco per il disaccoppiamento dell’HF dalla tensione di servizio con carattere di filtro passa-basso]

---
[question:AF419]

---
[question:AF418]

---
## Caratteristiche HF dei condensatori

* Grandi capacità (ad es. condensatori elettrolitici) utilizzabili solo a basse frequenze
* Per applicazioni HF, combinazione di diversi valori di capacità per coprire un’ampia banda di frequenza

---
[question:AF415]

---
## Guadagno totale di un amplificatore di potenza

<left>
[picture:470:a_verstaerker_gesamtverstaerkung:Schema a blocchi di un amplificatore con guadagno e perdita per stadio]
</left>
<right>
* Determinato dalla differenza tra potenza d’uscita e potenza d’ingresso
* Calcolo mediante sottrazione con segno dei valori in dBm
</right>

---
[question:AF428]
---
#### Procedimento di soluzione

* dato: $P_1 = \qty{0,3}{\milli\watt}$ o $\qty{-5}{\dBm}$
* dato: $P_2 = \qty{20}{\watt}$ o $\qty{43}{\dBm}$
* richiesto: $g$

<left>
<fragment>
$\begin{split}g &= P_2 - P_1\\ &= \qty{43}{\dBm} - (\qty{-5}{\dBm})\\ &= \qty{43}{\dBm} + \qty{5}{\dBm}\\ &= \qty{48}{\dB}\end{split}$
</fragment>
</left>
<right>
<fragment>
$\small\begin{split}g &= \qty{10 \cdot \log_{10}{\left(\frac{P_2}{P_1}\right)}}{\dB}\\ &= \qty{10 \cdot \log_{10}{\left(\frac{\qty{20}{\watt}}{\qty{0,3}{\milli\watt}}\right)}}{\dB} \\ &\approx \qty{48}{\dB}\end{split}$
</fragment>
</right>