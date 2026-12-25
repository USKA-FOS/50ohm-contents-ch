[index:ORNI]

Nella dichiarazione di emissione per un impianto radioamatoriale, le distanze di sicurezza per le persone necessarie possono essere determinate con diversi metodi. Oltre al calcolo del campo lontano descritto nella sezione precedente, sono ammesse anche misurazioni e simulazioni. I valori limite solitamente utilizzati per questo li abbiamo già conosciuti nelle sezioni [sec:personenschutzabstand_2] e [sec:personenschutzabstand_grenzwerte].

Poiché misurazioni e simulazioni sono difficili da interrogare in modo significativo in un esame scritto, le seguenti domande d'esame si limitano ai calcoli con la formula approssimata. In tutti gli esercizi, la condizione necessaria $d > \frac{\lambda}{2\pi}$ è soddisfatta. La verifica di questa condizione è già stata trattata nelle domande delle sezioni [sec:naeherungsformel_1] e [sec:naeherungsformel_2]. Prova ora a risolvere i seguenti esercizi utilizzando la formula approssimata della sezione precedente.

<law>
Le prescrizioni legali dell'Ordinanza sulla protezione dalle radiazioni non ionizzanti (**ORNI**) sono trattate nella sezione [sec:effektive_strahlungsleistung_erp_1].
</law>

<attention>
**Non confondere potenza del trasmettitore, ERP ed EIRP**

Potenza del trasmettitore $P_\mathrm{S}$: la potenza all'uscita del trasmettitore-ricevitore. Da qui partono tutti i calcoli.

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

[question:AK106]
[question:AK108]
[question:AK109]
[question:AK110]
[question:AK111]
[question:AK112]

<indepth>
**Influenza del metodo di modulazione**

Nel calcolo della distanza di sicurezza per le persone, deve essere considerata la potenza di trasmissione rilevante per il rispettivo metodo di modulazione. La potenza di picco durante la modulazione (PEP) non corrisponde alla potenza di trasmissione media per ogni metodo di modulazione.

Per RTTY e FM, per il calcolo si può utilizzare la piena potenza di trasmissione indicata. Per altre modalità operative può essere necessaria una conversione.

Per la Svizzera, sono determinanti i requisiti vigenti dell'Ordinanza sulla protezione dalle radiazioni non ionizzanti (ORNI). Il calcolo deve garantire che i corrispondenti valori limite di immissione siano rispettati.
</indepth>

[question:AK107]

Per le tre domande successive, la procedura è più o meno la stessa. Per il calcolo dell'intensità di campo elettrico sono necessari la potenza al punto di alimentazione dell'antenna, il fattore di guadagno e la distanza.

[question:AK113]
[question:AK114]
[question:AK115]
