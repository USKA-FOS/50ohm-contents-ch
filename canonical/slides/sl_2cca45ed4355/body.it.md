## Antenna di eccitazione (Feed)

<left>
[picture:850:a_parabolspiegel_schnitt:Sezione di un riflettore parabolico con antenna]
</left>
<right>
* Nel punto focale davanti al riflettore parabolico viene posizionata l'antenna di eccitazione
* Adatte: dipoli, antenne elicoidali (polarizzazione circolare) e antenne a tromba
</right>

---
## Antenna elicoidale

<left>
[picture:10107:a_helixantenne_folie:Antenna elicoidale]
</left>
<right>
* Spirale di filo davanti a un disco riflettore
* Genera polarizzazione circolare
</right>
<note>
* Il senso di avvolgimento della spirale determina il senso di rotazione; il disco riflettore non lo inverte
* Il riflettore parabolico inverte il senso di rotazione: per un'irradiazione circolare destrorsa (ad es. uplink verso QO-100) serve una spirale sinistrorsa
</note>

---
## Antenna a tromba e guida d'onda

<left>
[picture:1105:a_hornstrahler_folie:Antenna a tromba]
</left>
<right>
* Le antenne a tromba possono essere alimentate da una guida d'onda
* Nelle guide d'onda, cioè tubi metallici, l'energia a microonde viene guidata per riflessione sulle pareti esterne
</right>

---
## Guida d'onda in dettaglio

* Le guide d'onda conducono le microonde riflettendole sulle loro pareti esterne metalliche
* Attraverso una tromba l'onda viene irradiata; le onde ricevute, al contrario, entrano nella guida d'onda attraverso la tromba

---
[question:AG225]
--- style="font-size: 0.8em;"
## Guadagno di un riflettore parabolico

$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot d}{\lambda}\right)^2 \cdot \eta\right)}\unit{\dBi}$

* Calcolo con la formula nella raccolta di formule
* Dipende dal rapporto diametro/lunghezza d’onda e dal rendimento $\eta$
* Solitamente guadagno molto elevato

---
[question:AG226]
--- style="font-size: 0.8em;"
## Procedimento di soluzione

* dati: $d = \qty{30}{\centi\meter}$, $f = \qty{5,7}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$; richiesto: $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{5,7}{\giga\hertz}} \approx \qty{0,053}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,3}{\meter}}{\qty{0,053}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{25,1}{\dBi}$
</fragment>
---
[question:AG227]
--- style="font-size: 0.8em;"
## Procedimento di soluzione

* dati: $d = \qty{80}{\centi\meter}$, $f = \qty{5,7}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$; richiesto: $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{5,7}{\giga\hertz}} \approx \qty{0,053}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,8}{\meter}}{\qty{0,053}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{33,6}{\dBi}$
</fragment>
---
[question:AG228]
--- style="font-size: 0.8em;"
## Procedimento di soluzione

* dati: $d = \qty{80}{\centi\meter}$, $f = \qty{10,4}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$; richiesto: $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{10,4}{\giga\hertz}} \approx \qty{0,029}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,8}{\meter}}{\qty{0,029}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{38,8}{\dBi}$
</fragment>
---
[question:AG229]
--- style="font-size: 0.8em;"
## Procedimento di soluzione

* dati: $d = \qty{120}{\centi\meter}$, $f = \qty{10,4}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$; richiesto: $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{10,4}{\giga\hertz}} \approx \qty{0,029}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{1,2}{\meter}}{\qty{0,029}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{42,3}{\dBi}$
</fragment>