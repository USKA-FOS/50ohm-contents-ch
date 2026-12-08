### Generazione

<left>
[picture:951:a_frequenzmodulation_schaltung:Modulatore per la generazione di FM]
</left>
<right>
* La capacità di un oscillatore viene modificata dal segnale BF
* Ad esempio con un diodo a capacità variabile
* La frequenza di modulazione determina la frequenza di variazione della portante RF
</right>
<note>
Sarà considerato di nuovo più avanti nel capitolo sul trasmettitore
</note>

---
[question:AE303]
---
[question:AE301]
---
### Suscettibilità ai disturbi

* L'informazione da trasmettere è contenuta nella variazione di frequenza della portante
* Le fluttuazioni di ampiezza non hanno alcun effetto
* Spesso internamente viene utilizzato un amplificatore limitatore
* Insensibile ai disturbi impulsivi causati da scintille d'accensione, motori elettrici o simili $\rightarrow$ adatto per il funzionamento mobile

---
[question:AE302]
---
### Deviazione

* Determina di quanto varia la frequenza dell'oscillatore in base all'ampiezza del segnale modulante
* Ampiezza maggiore nel segnale BF $\leftrightarrow$ deviazione maggiore nella portante
* Deviazione maggiore $\rightarrow$ volume maggiore nel segnale demodulato

---
[question:AE305]
--- style="font-size: smaller;"
### Larghezza di banda

<left>
[picture:910:a_bandbreite_fm:Larghezza di banda in FM]
$B \approx 2 \cdot \left(\Delta f_{\textrm{T}} + f_{\textrm{mod max}}\right)$
</left>
<right>
* Larghezza di banda occupata: deviazione e massima frequenza di modulazione
* Per deviazione piccola e frequenza di modulazione bassa $\rightarrow$ *formula di Carson*
* Frequenza di modulazione più alta o deviazione maggiore $\rightarrow$ larghezza di banda maggiore
* Sono possibili disturbi sul canale adiacente
</right>

<note>
Circa $\qty{99}{\percent}$ della potenza di trasmissione si trova nella larghezza di banda
</note>
---
[question:AE306]
---
[question:AE307]
---
[question:AE304]
---
[question:AE309]
---
#### Procedimento di soluzione
* dato: $f_{\textrm{mod max}} = \qty{2}{\kilo\hertz}$
* dato: $\Delta f_{\textrm{T}} = \qty{1,8}{\kilo\hertz}$
* richiesto: $B$

<fragment>
$\begin{split} B &\approx 2 \cdot (\Delta f_{\textrm{T}} + f_{\textrm{mod max}})\\ &= 2 \cdot (\qty{1,8}{\kilo\hertz} + \qty{2}{\kilo\hertz}) = \qty{7,6}{\kilo\hertz} \end{split}$
</fragment>
---
[question:AE308]
---
#### Procedimento di soluzione
* dato: $f_{\textrm{mod max}} = \qty{2,7}{\kilo\hertz}$
* dato: $\Delta f_{\textrm{T}} = \qty{2,5}{\kilo\hertz}$
* richiesto: $B$

<fragment>
$\begin{split} B &\approx 2 \cdot (\Delta f_{\textrm{T}} + f_{\textrm{mod max}})\\ &= 2 \cdot (\qty{2,5}{\kilo\hertz} + \qty{2,7}{\kilo\hertz}) = \qty{10,4}{\kilo\hertz} \end{split}$
</fragment>
---
[question:AE311]
---
#### Procedimento di soluzione
* dato: $B = \qty{10}{\kilo\hertz}$
* dato: $\Delta f_{\textrm{T}} = \qty{2,5}{\kilo\hertz}$
* richiesto: $f_{\textrm{mod max}}$

<fragment>
$\begin{split} B &\approx 2 \cdot (\Delta f_{\textrm{T}} + f_{\textrm{mod max}})\\ \Rightarrow f_{\textrm{mod max}} &= \frac{B}{2} - \Delta f_{\textrm{T}}\\ &= \frac{\qty{10}{\kilo\hertz}}{2} - \qty{2,5}{\kilo\hertz} = \qty{2,5}{\kilo\hertz} \end{split}$
</fragment>
---
[question:AE312]
---
#### Procedimento di soluzione
* dato: $B = \qty{10}{\kilo\hertz}$
* dato: $f_{\textrm{mod max}} = \qty{2,7}{\kilo\hertz}$
* richiesto: $\Delta f_{\textrm{T}}$

<fragment>
$\begin{split} B &\approx 2 \cdot (\Delta f_{\textrm{T}} + f_{\textrm{mod max}})\\ \Rightarrow \Delta f_{\textrm{T}} &= \frac{B}{2} - f_{\textrm{mod max}}\\ &= \frac{\qty{10}{\kilo\hertz}}{2} - \qty{2,7}{\kilo\hertz} = \qty{2,3}{\kilo\hertz} \end{split}$
</fragment>
---
[question:AE310]
---
[question:AE314]
