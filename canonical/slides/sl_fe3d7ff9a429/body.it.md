---
## Carico fittizio nella gamma HF

<left>
[picture:47:a_dummy_load:Carico fittizio composto da più catene di resistenze]
</left>
<right>
* Spesso è costituito da più resistenze parziali per una migliore dissipazione termica e capacità di carico
* Le resistenze possono essere collegate in parallelo, in serie o in combinazione
</right>
---

* Valori di resistenza identici garantiscono una distribuzione uniforme della potenza dissipata
* Il calcolo avviene secondo la legge di Ohm e le regole per i collegamenti in serie e in parallelo

---
[question:AI601]

--- style="font-size: smaller;"
#### Procedimento risolutivo
<left>
* dato: $R = \qty{150}{\ohm}$
* dato: $N_\mathrm{S} = 4$ (in serie per ramo)
* dato: $P_R = \qty{1}{\watt}$
</left>
<right>
* dato: $R_\mathrm{ges} = \qty{50}{\ohm}$
* richiesto: numero $n$ delle resistenze, $P$
</right>

<fragment>
Numero di rami in parallelo da $R_\mathrm{ges} = \frac{N_\mathrm{S}}{N_\mathrm{P}} \cdot R$:
$N_\mathrm{P} = \frac{N_\mathrm{S} \cdot R}{R_\mathrm{ges}} = \frac{4 \cdot \qty{150}{\ohm}}{\qty{50}{\ohm}} = 12$
$n = N_\mathrm{S} \cdot N_\mathrm{P} = 4 \cdot 12 = 48$
</fragment>
<fragment>
$P = n \cdot P_R = 48 \cdot \qty{1}{\watt} = \qty{48}{\watt}$
</fragment>

---
### Carico fittizio con uscita di misura

* Può essere utilizzato per la misurazione indiretta della potenza d’uscita di un trasmettitore
* Un raddrizzatore del valore di picco converte la tensione HF in tensione continua

---
[question:AI602]

---
### Misurazione della potenza d’uscita HF tramite partitore di tensione

* Un carico fittizio con presa intermedia consente una determinazione approssimativa della potenza
* La tensione parziale HF viene calcolata in base al rapporto del partitore di tensione
* È possibile effettuare la misurazione con una sonda HF e un multimetro

---
[question:AI603]

