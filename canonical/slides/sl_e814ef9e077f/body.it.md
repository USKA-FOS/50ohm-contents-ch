## Onda fondamentale e armoniche

* Un segnale sinusoidale ideale consiste solo della sua onda fondamentale (1ª armonica)
* Le deviazioni dalla forma sinusoidale generano multipli interi della frequenza fondamentale
* Questi multipli sono chiamati armoniche

--- style="font-size: smaller;"
### Rappresentazione nello spettro di frequenza

<left>
[picture:869:zusammenhang_oberwellen_harmonische:Relazione tra armoniche superiori e armoniche]
</left>
<right>
* 1ª armonica = frequenza fondamentale
* 2ª armonica = frequenza doppia della fondamentale
* 3ª armonica = frequenza tripla della fondamentale
* Tutte le armoniche sono numerate con un numero d'ordine (n)
</right>
<note>
A seconda della distorsione del segnale, si generano più armoniche pari o armoniche dispari.
I segnali rettangolari (ad esempio per sovramodulazione dell'amplificatore) contengono principalmente armoniche dispari.
I segnali a dente di sega contengono sia armoniche pari che dispari.
</note>

--- style="font-size: smaller;"
### Armoniche superiori – Multipli della frequenza fondamentale

<left>
[picture:595:a_oberwellen:Segnale composto da oscillazione fondamentale e armoniche superiori]
</left>
<right>
* Un segnale non idealmente sinusoidale contiene inoltre armoniche superiori
* Le armoniche superiori sono multipli interi della frequenza fondamentale
* 1ª armonica superiore = 2ª armonica = frequenza doppia della fondamentale
* 2ª armonica superiore = 3ª armonica = frequenza tripla della fondamentale
</right>

---
[question:AB403]

---
[question:AB401]

---
[question:AB402]

---
## Analisi delle armoniche superiori con l'analizzatore di spettro

* Anche un segnale apparentemente sinusoidale può contenere armoniche superiori significative
* Le componenti delle armoniche superiori vengono misurate con un analizzatore di spettro
* Rappresentazione nel dominio della frequenza (Frequency-Domain)
* Le ampiezze delle armoniche superiori vengono visualizzate in scala logaritmica

---
[question:AI615]

---
[question:AI614]

---
## Calcolo delle armoniche e delle armoniche superiori

* Frequenze armoniche = Frequenza fondamentale × Numero d'ordine (n)
* Frequenze delle armoniche superiori = Frequenza fondamentale × (n + 1)

---
[question:AJ201]

---
#### Procedimento di soluzione
* dato: $f = \qty{3,730}{\mega\hertz}$
* richiesto: $f$ della 2ª armonica

<fragment>
$2 \cdot f = 2 \cdot \qty{3,730}{\mega\hertz} = \qty{7,460}{\mega\hertz}$
</fragment>

---
[question:AJ205]

---
#### Procedimento di soluzione
* dato: $f = \qty{144,690}{\mega\hertz}$
* richiesto: $f$ come 2ª armonica dispari

<fragment>
2ª armonica dispari = 3ª armonica
  
$3 \cdot f = 3 \cdot \qty{144,690}{\mega\hertz} = \qty{434,070}{\mega\hertz}$
</fragment>
---
[question:AJ202]

---
#### Procedimento di soluzione
* dato: $f = \qty{7,050}{\mega\hertz}$
* richiesto: $f$ come 3ª armonica

<fragment>
$3 \cdot f = 3 \cdot \qty{7,050}{\mega\hertz} = \qty{21,150}{\mega\hertz}$
</fragment>

---
[question:AJ206]

---
#### Procedimento di soluzione
* dato: $f = \qty{144,300}{\mega\hertz}$
* richiesto: più armoniche

<fragment>
$\begin{split}2 \cdot \qty{144,300}{\mega\hertz} &= \qty{288,600}{\mega\hertz}\\ 3 \cdot \qty{144,300}{\mega\hertz} &= \bold{\qty{432,900}{\mega\hertz}}\\ &\vdots\\ 9 \cdot \qty{144,300}{\mega\hertz} &= \bold{\qty{1298,700}{\mega\hertz}}\end{split}$
</fragment>
