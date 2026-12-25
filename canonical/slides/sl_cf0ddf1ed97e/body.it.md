<left>
[photo:212:a_oszilloskop:Oscilloscopio digitale]
</left>
<right>
* Mostra l'andamento temporale delle tensioni
* Misura la forma d'onda del segnale
</right>
---
[question:AI301]
---
[question:AI304]
---
### Larghezza di impulso

<left>
[picture:1005:a_impulsbreite:Determinazione della larghezza di impulso di un segnale rettangolare non ideale]
</left>
<right>
Definizione: la larghezza di impulso si trova al 50% del valore di picco
</right>
---
[question:AI303]
---
### Trigger

<left>
[photo:219:a_oszilloskop_x-ablenkung:Senza tensione d'ingresso, sullo schermo di un oscilloscopio analogico si muove solo un punto da sinistra a destra, qui con una velocità di una divisione per secondo.]
</left>
<right>
* Il trigger valuta il segnale applicato
* Ad esempio, la tensione 0 attraversata da negativo a positivo
* In questo modo, per un'onda può essere mostrata un'immagine stazionaria
</right>
---
[question:AI302]
---
### Sonde

<left>
[photo:223:a_oszilloskop_tastkoepfe:Sonde con diverse punte di prova. Le pinze a coccodrillo sono state rimosse per questa ripresa.]
</left>
<right>
* Per la misurazione della tensione
* Punta costruita come gancio o ago
* La massa di riferimento è solitamente collegata tramite una pinza a coccodrillo separata
* Le sonde 10:1 riducono la tensione a un decimo
</right>
---
### Misurazione con un oscilloscopio

[photo:224:a_oszilloskop_messung:Misurazione con una sonda. Tra i diodi D1 e D2 si vede la punta di prova e più a sinistra la pinza a coccodrillo per la connessione di massa.]
---
[question:AI305]
---
### Procedimento risolutivo
* dati: $R = \qty{50}{\ohm}$
* dati: (dalla rappresentazione) $\hat{U} = \qty{100}{\volt}$
* incognita: $P_{\textrm{PEP}}$

<fragment>
$\begin{split} P_{\textrm{PEP}} &= \frac{U_{\textrm{eff}}^2}{R} = \frac{\left(\frac{\qty{100}{\volt}}{\sqrt{2}}\right)^2}{\qty{50}{\ohm}}\\ &=\frac{\frac{(\qty{100}{\volt})^2}{2}}{\qty{50}{\ohm}} = \frac{\qty{5000}{\volt\squared}}{\qty{50}{\ohm}} = \qty{100}{\watt} \end{split}$
</fragment>
---
[question:AI306]
---
### Procedimento risolutivo
* dati: $R=\qty{50}{\ohm}$
* dati: (dalla rappresentazione con sonda 10:1) $\hat{U} = \qty{6}{\volt}\cdot 10$
* incognita: $P_{\textrm{PEP}}$

<fragment>
$\begin{split} P_{\textrm{PEP}} &= \frac{U_{\textrm{eff}}^2}{R} = \frac{\left(\frac{\qty{6}{\volt}\cdot 10}{\sqrt{2}}\right)^2}{\qty{50}{\ohm}}\\ &=\frac{\frac{(\qty{60}{\volt})^2}{2}}{\qty{50}{\ohm}} = \qty{36}{\watt} \end{split}$
</fragment>

---
## Impulso

<left>
* Un segnale salta da un valore a uno più alto e a un tempo successivo ritorna indietro
* La durata dell'impulso viene misurata dal centro del fronte di salita al centro del fronte di discesa
</left>
<right>
[picture:57:e_impuls:Impulso in un oscilloscopio]
</right>
---
[question:EI303]