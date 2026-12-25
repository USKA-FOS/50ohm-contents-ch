## Trasformata di Fourier e scomposizione dei segnali

* I segnali possono essere rappresentati sia nel dominio del tempo che in quello della frequenza  
* Nel dominio del tempo: asse X $\rightarrow$ tempo, asse Y $\rightarrow$ tensione o potenza  
* Nel dominio della frequenza: asse X $\rightarrow$ frequenza, asse Y $\rightarrow$ ampiezza o potenza

---

## Scomposizione dei segnali

* Ogni segnale periodico può essere rappresentato come sovrapposizione di oscillazioni sinusoidali  
* Ogni oscillazione sinusoidale ha una determinata frequenza, ampiezza e fase  
* Questo principio permette di scomporre segnali complessi nelle loro componenti

---

## Trasformata di Fourier

* Procedimento matematico complesso che analizza un segnale nel tempo  
* Mostra quali oscillazioni sinusoidali (frequenze) sono contenute nel segnale  
* Il risultato è rappresentato come spettro di frequenza (asse X: frequenza, asse Y: ampiezza/potenza)

---

## Trasformata di Fourier veloce (FFT)

* Calcolo efficiente della trasformata di Fourier discreta (DFT)  
* Riduce notevolmente il carico computazionale  
* Ampiamente diffusa in software e hardware per l'elaborazione dei segnali

--- style="font-size: smaller;"

## Spettri di forme d'onda tipiche

* *Sinusoide*: solo una frequenza: $f$
* *Onda quadra*: solo multipli dispari: $f$, $3f$, $5f$, $7f$, ...
* *Onda a dente di sega*: tutti i multipli interi: $f$, $2f$, $3f$, $4f$, ...
* *Onda triangolare*: solo multipli dispari: $f$, $3f$, $5f$, $7f$, ... (le armoniche superiori decadono più rapidamente rispetto all'onda quadra)

Nell'esame bisogna solo saper distinguere la sinusoide dall'onda quadra. 

<note>
Sia il segnale a onda quadra che quello triangolare contengono solo armoniche dispari. La differenza sta nel decadimento delle ampiezze: nel segnale triangolare le armoniche superiori diventano significativamente più piccole più rapidamente.
</note>

---

[question:AF630]

---

[question:AB404]

---

[question:AB405]

---

[question:AB406]

---

[question:AB407]
