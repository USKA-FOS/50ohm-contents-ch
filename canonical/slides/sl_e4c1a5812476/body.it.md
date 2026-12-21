--- style="font-size: smaller;"
* I convertitori/transverter miscelano il segnale utile con una frequenza dell’oscillatore; questa viene spesso generata per moltiplicazione di frequenza
* Se la frequenza dell’oscillatore è inferiore al segnale utile, la frequenza più alta del segnale utile può essere miscelata direttamente alla frequenza di uscita più alta del convertitore/transverter
* Se la frequenza dell’oscillatore è superiore al segnale utile, un segnale SSB viene invertito (USB $\rightarrow$ LSB e LSB $\rightarrow$ USB)

---
[question:AF301]
---
[question:AF501]
--- style="font-size: smaller;"
#### Procedimento risolutivo
* dato: $f_\mathrm{OSZ,o} = \qty{440}{\mega\hertz} - \qty{30}{\mega\hertz} = \qty{410}{\mega\hertz}$
* dato: $f_\mathrm{OSZ,u} = \qty{436}{\mega\hertz} - \qty{28}{\mega\hertz} = \qty{408}{\mega\hertz}$
* dato: $n = 9$
* richiesto: $f_\mathrm{Quarz,1}, f_\mathrm{Quarz,2}$

<fragment>
$f_\mathrm{Quarz,1} = \frac{f_\mathrm{OSZ,u}}{n} = \frac{\qty{408}{\mega\hertz}}{9} = \qty{45,333}{\mega\hertz}$
$f_\mathrm{Quarz,2} = \frac{f_\mathrm{OSZ,o}}{n} = \frac{\qty{410}{\mega\hertz}}{9} = \qty{45,556}{\mega\hertz}$
</fragment>
---
[question:AF502]
--- style="font-size: smaller;"
#### Procedimento risolutivo
* dato: $f_\mathrm{OSZ,o} = \qty{434}{\mega\hertz} - \qty{30}{\mega\hertz} = \qty{404}{\mega\hertz}$
* dato: $f_\mathrm{OSZ,u} = \qty{430}{\mega\hertz} - \qty{28}{\mega\hertz} = \qty{402}{\mega\hertz}$
* dato: $n = 9$
* richiesto: $f_\mathrm{Quarz,1}, f_\mathrm{Quarz,2}$

<fragment>
$f_\mathrm{Quarz,1} = \frac{f_\mathrm{OSZ,u}}{n} = \frac{\qty{402}{\mega\hertz}}{9} = \qty{44,667}{\mega\hertz}$
$f_\mathrm{Quarz,2} = \frac{f_\mathrm{OSZ,o}}{n} = \frac{\qty{404}{\mega\hertz}}{9} = \qty{44,889}{\mega\hertz}$
</fragment>
