[index:ORNI]

Nella dichiarazione di emissione per un impianto radioamatoriale, le distanze di sicurezza per le persone richieste possono essere determinate con vari metodi. Oltre al calcolo del campo lontano descritto nella sezione precedente, sono ammesse anche misurazioni e simulazioni. I valori limite comuni per questo li abbiamo già conosciuti nelle sezioni [sec:personenschutzabstand_2] e [sec:personenschutzabstand_grenzwerte].

Poiché misurazioni e simulazioni sono difficili da interrogare in modo significativo in un esame scritto, le seguenti domande d'esame si limitano ai calcoli con la formula approssimata. In tutti gli esercizi è soddisfatta la condizione richiesta $d > \frac{\lambda}{2\pi}$. La verifica di questa condizione è già stata trattata nelle domande delle sezioni [sec:naeherungsformel_1] e [sec:naeherungsformel_2]. Prova ora a risolvere i seguenti esercizi utilizzando la formula approssimata della sezione precedente.

<law>
Le prescrizioni legali dell'Ordinanza sulla protezione dalle radiazioni non ionizzanti (**ORNI**) sono trattate nella sezione [sec:effektive_strahlungsleistung_erp_1].
</law>

<attention>
**Non confondere potenza del trasmettitore, ERP ed EIRP**

Potenza del trasmettitore $P_\mathrm{S}$: la potenza all'uscita del trasmettitore. Se viene utilizzato uno stadio finale, conta la sua potenza d’uscita.

Perdite del cavo $a$: l'attenuazione tra trasmettitore e antenna in dB (raccolta di formule UFCOM).

ERP:

$P_\mathrm{ERP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a}{\qty{10}{\dB}}}$

con il guadagno in dBd, cioè riferito al dipolo a semionda.

EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_i - a}{\qty{10}{\dB}}}$

con il guadagno in dBi, cioè riferito al radiatore sferico.

Da ciò segue

$P_\mathrm{EIRP} = P_\mathrm{ERP} \cdot 1,64$

(+2,15 dB)
</attention>

<indepth>
**Influenza del metodo di modulazione**

Per le frequenze nei seguenti esercizi è determinante la potenza mediata su 6 minuti (vedi sezione [sec:personenschutzabstand_grenzwerte]). In RTTY e FM la potenza è costante durante la trasmissione, quindi nei seguenti esercizi calcoliamo con la piena potenza di trasmissione. In SSB e CW la potenza media è inferiore alla potenza di picco (PEP).
</indepth>

[question:AK106]
[question:AK108]
[question:AK109]
[question:AK110]
[question:AK111]
[question:AK112]

[question:AK107]

Nelle prossime tre domande si cerca l'intensità del campo elettrico. Determina prima la potenza irradiata EIRP e inseriscila con la distanza nella formula approssimata. In AK113 e AK114 calcoli l'EIRP dalla potenza di trasmissione e dal guadagno d'antenna, in AK115 dall'ERP dato.

[question:AK113]
[question:AK114]
[question:AK115]
