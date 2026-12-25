--- style="font-size: 0.8em;"
## Linea bifilare

* L'impedenza caratteristica $Z_0$ dipende dal rapporto tra il doppio della distanza tra i centri dei conduttori ($a$) e il diametro del conduttore ($d$) nonché dal materiale dielettrico/isolante
* Formula dalla raccolta di formule con $\epsilon_\mathrm{r}$ come costante dielettrica relativa:

<fragment>
$Z_0 = \dfrac{\qty{120}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{2 \cdot a}{d}\right)}$
</fragment>

---
[question:AG305]
--- style="font-size: 0.8em;"
## Procedimento risolutivo
* dati: $d = \qty{2}{\milli\meter}$, $a = \qty{20}{\centi\meter}$, $\epsilon_\mathrm{r} \approx 1$ (aria)
* richiesto: $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{120}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{2 \cdot a}{d}\right)}\\ &= \dfrac{\qty{120}{\ohm}}{\sqrt{1}} \cdot \ln{\left(\dfrac{2 \cdot \qty{200}{\milli\meter}}{\qty{2}{\milli\meter}}\right)}\\ &\approx \qty{635}{\ohm}\end{split}$
</fragment>
--- style="font-size: 0.8em;"
## Linea coassiale

* L'impedenza caratteristica $Z_0$ dipende dal rapporto tra il diametro interno del conduttore esterno ($D$) e il diametro del conduttore interno ($d$) nonché dal materiale dielettrico/isolante
* Formula dalla raccolta di formule con $\epsilon_\mathrm{r}$ come costante dielettrica relativa:

<fragment>
$Z_0 = \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}$
</fragment>

---
[question:AG306]
--- style="font-size: 0.8em;"
## Procedimento risolutivo
* dati: $D = \qty{5}{\milli\meter}$, $d = \qty{1}{\milli\meter}$, $\epsilon_\mathrm{r} \approx 1$ (aria)
* richiesto: $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}\\ &= \dfrac{\qty{60}{\ohm}}{\sqrt{1}} \cdot \ln{\left(\dfrac{\qty{5}{\milli\meter}}{\qty{1}{\milli\meter}}\right)}\\ &\approx \qty{97}{\ohm}\end{split}$
</fragment>
---
[question:AG307]
--- style="font-size: 0.8em;"
## Procedimento risolutivo
* dati: $d = \qty{0,7}{\milli\meter}$, $D = \qty{4,4}{\milli\meter}$, $\epsilon_\mathrm{r} = 2,29$ (PE)
* richiesto: $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}\\ &= \dfrac{\qty{60}{\ohm}}{\sqrt{2,29}} \cdot \ln{\left(\dfrac{\qty{4,4}{\milli\meter}}{\qty{0,7}{\milli\meter}}\right)}\\ &\approx \qty{72,9}{\ohm} \approx \qty{75}{\ohm}\end{split}$
</fragment>
---
## Adattamento

* Quando si collega un componente o un'antenna che presenta esattamente l'impedenza caratteristica della linea, si parla di adattamento
* In caso di adattamento, le onde non vengono riflesse alla terminazione

---
[question:AG304]