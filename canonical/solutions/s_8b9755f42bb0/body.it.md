# Soluzione 1:

Un dipolo a semionda per questa frequenza avrebbe una lunghezza di circa $\qty{315}{\meter}$ e quindi per la maggior parte dei radioamatori è difficilmente realizzabile. Nella pratica si utilizzano perciò spesso antenne fortemente accorciate, il cui rendimento è significativamente inferiore a quello di un dipolo a semionda non accorciato. Un guadagno d'antenna di $\qty{-20}{\dBd}$ è quindi del tutto plausibile. Poiché il cavo coassiale utilizzato ha solo una lunghezza ridotta, la sua attenuazione in questa banda di frequenza può essere trascurata.

Un indizio per la soluzione corretta della prossima domanda è già fornito dalla [tabella ausiliaria UFCOM delle bande di frequenza](https://www.bakom.admin.ch/dam/de/sd-web/NMOiPhk4y4w5/hilfstabellen_frequenzbaender.pdf). Lì è specificata come potenza massima per la banda dei $\qty{630}{\meter}$ un valore di $\qty{5}{\watt}$ EIRP. Pertanto, solo $\qty{0,5}{\watt}$ può essere la risposta corretta.

# Soluzione 2:

Per risolvere la domanda si può fare riferimento alla tabella con i rapporti di potenza nella raccolta di formule. Lì è indicato per $\qty{-20}{\dB}$ il fattore $\num{0,01}$.

$\qty{50}{\watt}\cdot 0,01 = \qty{0,5}{\watt}$

EIRP si riferisce a un radiatore isotropo. Rispetto a un radiatore isotropo, un dipolo ha un guadagno di 2.15 dB (fattore 1.64).

**Domanda supplementare: Calcola l'EIRP e valuta la conformità!**

$P_\mathrm{EIRP}=0{,}5\cdot 1{,}64$

${P_\mathrm{EIRP}=0{,}82\mathrm{W}}$

Confronto con i limiti legali

| Paese | Limite legale | Valore calcolato | Risultato |
| Germania | 5 W ERP | 0,5 W ERP | rispettato |
| Svizzera | 5 W EIRP | 0,82 W EIRP | rispettato |

%ARK: Confronto tra i due Paesi introdotto consapevolmente, per trattare sia ERP che EIRP.
