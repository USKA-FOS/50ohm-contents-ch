%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, Reihenfolge belassen

## Dal diodo al transistor
<left>
La funzione può essere immaginata così:
* Mediante un canale di controllo viene regolato il flusso di una chiusa
* Se non scorre acqua nel canale di controllo, la chiusa è chiusa
</left>
<right>
[picture:835:e_transistor_wehr_geschlossen:Il canale di controllo chiude completamente la chiusa]
</right>

--- data-transition="none"

## Dal diodo al transistor
<left>
La funzione può essere immaginata così:
* Se scorre un po' d'acqua nel canale di controllo, la chiusa si apre a metà
</left>
<right>
[picture:837:e_transistor_wehr_halb_offen:Il canale di controllo apre la chiusa a metà]
</right>

--- data-transition="none"

## Dal diodo al transistor
<left>
La funzione può essere immaginata così:
* Se scorre più acqua nel canale di controllo, la chiusa è completamente aperta
</left>
<right>
[picture:836:e_transistor_wehr_geoeffnet:Il canale di controllo apre completamente la chiusa]
</right>

---

[question:EC602]

---

[question:EC608]

---

### Transistor bipolare e simbolo circuitale

<left>
Regola mnemonica per PNP $\rightarrow$ Freccia Verso Piastra
</left>
<right>
[picture:374:e_schaltbild_npn_transistor:Simbolo circuitale transistor NPN]
[picture:375:e_schaltbild_pnp_transistor:Simbolo circuitale transistor PNP]
</right>

---

[question:EC607]

---

[question:EC606]

---

[question:EC605]

---

[question:EC609]

---

### Interruttore o amplificatore?
* Il pilotaggio può essere impostato in modo che il transistor blocchi o conduca completamente, allora si parla di transistor di commutazione.
* Il pilotaggio può essere impostato in modo che il transistor sia controllato in modo continuo, allora si parla di amplificatore.

---

[question:EC601]

---
[question:EC603]

---

## Tensione di pilotaggio e sua polarità
A seconda del tipo di transistor bipolare, valgono polarità diverse.

* Per un transistor NPN, per la commutazione in conduzione è necessaria una tensione di controllo positiva.
* Per un transistor PNP, per la commutazione in conduzione è necessaria una tensione di controllo negativa.

La tensione di controllo, come in un diodo al silicio, è di circa $\qty{0,6}{\volt}$.

---

[question:EC610]

---

Poiché oltre alla corrente di collettore anche la corrente di base scorre attraverso il transistor, attraverso il terminale dell'emettitore scorre la corrente maggiore.

---

[question:EC611]

--- style="font-size: smaller;"

###  Quando commuta in conduzione il transistor NPN?
La tensione base-emettitore è sufficiente e si trova a un potenziale positivo?
Qui bisogna prestare attenzione ai segni e ripensarli per i segni negativi, esempi:

* Base $\qty{+2}{\volt}$ ed Emettitore $\qty{+1,4}{\volt} \rightarrow$ La tensione base-emettitore è positiva e ammonta a $\qty{+0,6}{\volt}$
* Base $\qty{-5,6}{\volt}$ ed Emettitore $\qty{-6,2}{\volt} \rightarrow$ La tensione base-emettitore è positiva e ammonta a $\qty{+0,6}{\volt}$

---

O lo si riconosce intuitivamente o lo si calcola (tenendo conto dei segni).

$U_{ BE } = U_{ B } - U_{ E }$

---

[question:EC612]

---

[question:EC613]

--- style="font-size: smaller;"

### Quando commuta in conduzione il transistor PNP?
La tensione base-emettitore è sufficiente e si trova a un potenziale negativo?
Qui bisogna prestare attenzione ai segni e ripensarli per i segni negativi, esempi:

* Base $\qty{+5,6}{\volt}$ ed Emettitore $\qty{+6,2}{\volt} \rightarrow$ La tensione base-emettitore è negativa e ammonta a $\qty{-0,6}{\volt}$
* Base $\qty{-2}{\volt}$ ed Emettitore $\qty{-1,4}{\volt} \rightarrow$ La tensione base-emettitore è negativa e ammonta a $\qty{-0,6}{\volt}$

---

O lo si riconosce intuitivamente o lo si calcola (tenendo conto dei segni).

$U_{ BE } = U_{ B } - U_{ E }$

---

[question:EC614]

---

[question:EC615]

---

## Tipi di transistor
I transistor trattati finora sono chiamati *transistor bipolari*. Sono il tipo di transistor che negli anni '50 ha dato inizio a una rivoluzione tecnica e ha sostituito la valvola termoionica. A differenza dei transistor bipolari controllati in corrente, i *transistor ad effetto di campo (FET)* sono controllati in tensione, quindi non scorre alcuna corrente di controllo al loro interno. Con questi ci confronteremo più approfonditamente nel corso HB9 nella sezione *Transistor II*.

---

[question:EC604]
