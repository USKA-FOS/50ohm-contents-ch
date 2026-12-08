## Emissioni indesiderate da prodotti di miscelazione

<left>
[picture:243:a_unerwuenschte_aussendungen_bandpassfilter:Risposta in frequenza di un filtro passa-banda]
</left>
<right>
* Si formano nella preparazione di frequenza dei trasmettitori  
* I prodotti di miscelazione si formano nei miscelatori  
* I filtri passa-banda sopprimono i segnali indesiderati  
</right>

---

[question:AJ208]

---

[question:AJ211]

---

[question:AJ209]

--- style="font-size: smaller;"

### Armoniche e armoniche superiori

<left>
[picture:868:a_harmonische: Armoniche superiori (OW), Armoniche (Harm.) ed emissioni spurie (NA)]
</left>
<right>
* Multipli della frequenza fondamentale di un segnale  
* Differenza nella definizione e nella numerazione  
* 1ª armonica = frequenza fondamentale  
* 2ª armonica = 1ª armonica superiore  
* 3ª armonica = 2ª armonica superiore  
</right>
  
---

[question:AJ204]

---
#### Procedimento di soluzione
* dato: $f = \qty{29,5}{\mega\hertz}$
* dato: $n = 3$
* dato: Intervallo radio: $\qtyrange{87,5}{108,0}{\mega\hertz}$

<fragment>
$f \cdot n = \qty{29,5}{\mega\hertz} \cdot 3 = \qty{88,5}{\mega\hertz}$
</fragment>

---

[question:AJ203]

---
#### Procedimento di soluzione
* dato: $f = \qty{7,20}{\mega\hertz}$
* dato: $n = 4$
* richiesto: 3ª armonica superiore

<fragment>
$f \cdot n = \qty{7,20}{\mega\hertz} \cdot 4 = \qty{28,80}{\mega\hertz}$
</fragment>

---

### Formazione delle armoniche superiori

<left>
[picture:106:a_unerwuenschte_aussendungen_uebersteuerung:Segnale sovraeccitato]
</left>
<right>
* Causa: Sovraeccitazione degli stadi amplificatori  
* La limitazione dei picchi di ampiezza porta a distorsioni  
* Le armoniche superiori compaiono quando la forma sinusoidale non è ideale  
</right>

<note>
Le armoniche superiori e le armoniche si formano sempre quando si creano deviazioni dalla curva sinusoidale ideale.
</note>

---

[question:AJ207]

---

## Circuiti trappola per la soppressione

* Soppressione di singole armoniche superiori o armoniche  
* Circuito trappola: Attenua al massimo esattamente una frequenza  
* Le altre frequenze passano quasi indisturbate  

---

[question:AJ210]

---

## Emissioni spurie

* Si verifica in prossimità immediata del segnale di trasmissione  
* Difficile da sopprimere con filtri  
* Formazione dovuta all'amplificazione del microfono sovraeccitata  
* Allarga involontariamente il segnale di trasmissione (emissione spuria, prodotti secondari, «splatter»)  

---

[question:AJ219]

---

## Interferenze da tensione di alimentazione instabile

* Alimentatori scadenti generano tensione di ronzio  
* Può portare a emissioni AM  
* Le infiltrazioni BF influenzano il trasmettitore  
* Particolarmente problematico nei trasmettitori più vecchi  

---

[question:AJ222]

---

[question:AJ223]

---

## Valori limite per armoniche superiori ed emissioni spurie

* I radioamatori devono rispettare i valori limite
* L'UFCOM fa riferimento alla RIR1101, basata sulla ETSI EN 301 783
* Due intervalli di frequenza con requisiti diversi

---

### Sotto $\qty{30}{\mega\hertz}$

* Attenuazione di almeno $\qty{50}{\dB}$ rispetto alla PEP
* Non appena l'emissione indesiderata supera $\qty{50}{\micro\watt}$

---
[question:AJ224]
---

### $\qtyrange{30}{1000}{\mega\hertz}$

* Attenuazione di almeno $\qty{70}{\dB}$ rispetto alla PEP
* Non appena l'emissione indesiderata supera $\qty{50}{\micro\watt}$

---
[question:AJ225]
