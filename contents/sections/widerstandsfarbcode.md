Abbiamo ora conosciuto la resistenza e la sua unità $\unit{\ohm}$ (ohm). Nella pratica, tuttavia, sui resistori spesso non viene stampato il valore numerico. Invece, vengono utilizzati anelli colorati. Questi anelli colorati codificano il valore della resistenza.

<margin>
[picture:665:n_widerstandsfarbcodes: Un resistore con 4 anelli colorati]
</margin>

La figura [ref:n_widerstandsfarbcodes] mostra un resistore con quattro anelli colorati. Ogni colore corrisponde a un valore numerico, come mostrato nella tabella [ref:n_widerstandsfarbcodes_tabelle] nella colonna *Valore*:
* Il primo anello colorato corrisponde alla prima cifra, in questo caso *giallo*, quindi quattro.
* Il secondo anello colorato corrisponde alla seconda cifra, nel nostro esempio quindi *viola*, quindi sette.
* Il terzo anello colorato è il cosiddetto moltiplicatore (vedi tabella [ref:n_widerstandsfarbcodes_tabelle]), nel nostro caso *arancione*, quindi il valore 1000.

<webmargin>
| X:Colore | l:Valore | l:Moltiplicatore | l:Tolleranza |
| Argento | - | $\num{0,01}$ | $\qty{\pm 10}{\percent}$ |
| Oro | - | $\num{0,1}$ | $\qty{\pm 5}{\percent}$ |
| Nero | 0 | $\num{1}$ | - |
| Marrone | 1 | $\num{10}$ | $\qty{\pm 1}{\percent}$ |
| Rosso | 2 | $\num{100}$ | $\qty{\pm 2}{\percent}$ |
| Arancione| 3 | $\num{1000}$ | - |
| Giallo | 4 | $\num{10000}$ | - |
| Verde | 5 | $\num{100000}$ | - |
| Blu | 6 | $\num{1000000}$ | $\qty{\pm 0,25}{\percent}$ |
| Viola | 7 | $\num{10000000}$ | $\qty{\pm 0,1}{\percent}$ |
| Grigio | 8 | $\num{100000000}$ | - |
| Bianco | 9 | $\num{1000000000}$ | - |
| Nessuno | - | - | $\qty{\pm 20}{\percent}$ |
[table:n_widerstandsfarbcodes_tabelle:Tabella dei codici colore per resistenze]
</webmargin>

Il primo e il secondo anello insieme formano il numero 47. Moltiplicando questo numero per il moltiplicatore, si può calcolare il valore della resistenza:

$ 47 \cdot \qty{1000}{\ohm} = \qty{47000}{\ohm} = \qty{47}{\kilo\ohm} $

---

Rimane ancora un quarto anello colorato. Questo rappresenta la cosiddetta tolleranza, che indica quanto il valore reale della resistenza può discostarsi dal valore stampato.
Ulteriori dettagli si trovano nel capitolo [sec:widerstand_toleranz].

<indepth>
Nel nostro esempio, l'ultimo anello è *argento*, il che significa una tolleranza di $\qty{\pm 10}{\percent}$. Il valore vero della resistenza può essere $\qty{10}{\percent} \cdot \qty{47}{\kilo\ohm} = \qty{4,7}{\kilo\ohm}$ in più o in meno rispetto al valore indicato. Può quindi essere compreso tra $\qty{42,3}{\kilo\ohm}$ e $\qty{51,7}{\kilo\ohm}$.
</indepth>

---

La tabella con i codici colore non deve essere memorizzata. È disponibile come parte della raccolta di formule durante l'esame come ausilio. Tuttavia, si dovrebbe ricordare la disposizione degli anelli e il loro significato. Per esercitarsi, le seguenti domande possono essere risolte utilizzando il codice colore, per acquisire familiarità.

<indepth>
Esistono anche resistenze con più di quattro anelli colorati. Queste però non sono rilevanti per l'esame. Anche altri componenti sono spesso contrassegnati con anelli colorati.
</indepth>

[question:NC107]
[question:NC105]
[question:NC106]
[question:NC104]
[question:NC103]
[question:NC102]
[question:NC108]
[question:NC109]
[question:NC110]
