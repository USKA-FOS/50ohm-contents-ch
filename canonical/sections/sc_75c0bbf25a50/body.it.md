%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen

Un alimentatore a commutazione (in inglese switched-mode power supply) converte una tensione alternata in una tensione continua stabilizzata. Per fare ciò, prima raddrizza la tensione d’ingresso, poi la commuta molto rapidamente accendendola e spegnendola, la trasforma così efficientemente nella tensione desiderata e infine la livella. Vedremo nel dettaglio come funziona nel corso HB9 nel capitolo [sec:schaltnetzteil_2].

<margin>
[photo:308:e_Ferritkerntrafo im Schaltnetzteils:Vista interna di un alimentatore a commutazione per $\qty{13,8}{\volt}$ e $\qty{35}{\ampere}$ con un piccolo trasformatore a nucleo di ferrite tra i due dissipatori, peso $\qty{2}{\kilo\gram}$]
</margin>

L’alimentatore a commutazione presenta diverse proprietà positive rispetto a un alimentatore lineare regolato:

* Alto rendimento anche a tensioni nominali basse e con carichi variabili
* Peso e volume ridotti, poiché grazie all’alta frequenza si utilizzano trasformatori più piccoli e condensatori di filtro secondari
* Buona regolabilità
* Peso inferiore, dissipatori più piccoli e quindi minore ingombro rispetto a un alimentatore lineare regolato (vedi paragrafo: Stabilizzazione della tensione)

[question:ED302]

Ma le alte frequenze comportano anche proprietà negative:

* Disturbi ad alta frequenza, a causa del funzionamento a commutazione con alte frequenze sono necessarie misure per migliorare l’EMC
* Circuito complesso, più componenti necessari, maggiore probabilità di guasto

[question:ED303]
