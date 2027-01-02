I componenti SMD sono grandi solo pochi millimetri. SMD sta per Surface-Mounted Device (in italiano: componente montato in superficie). A differenza dei componenti classici, non hanno terminali a filo, ma vengono saldati direttamente sul circuito stampato – senza fori per i fili di collegamento. Di seguito ci occupiamo della marcatura delle resistenze SMD.

<margin>
[photo:318:e_platine_smd:Circuito stampato con componenti SMD]
</margin>

---

La figura [ref:e_smd] mostra una resistenza SMD. Per indicare il valore della resistenza, su di essa sono stampati dei numeri – in questo caso le cifre 113. La grandezza della resistenza si ottiene quindi come segue: si prendono tutte le cifre tranne l'*ultima* come valore numerico puro. Nell'esempio 113 si ottiene quindi *11* come valore numerico. L'*ultima* cifra indica la *potenza di dieci* per cui le altre cifre devono essere moltiplicate. Un 1 sta per la prima potenza di dieci $10^1$, un 2 per la seconda potenza di dieci $10^2$ e così via.

<margin>
[picture:1006:e_smd:Componente SMD]
</margin>

Nel nostro esempio otteniamo quindi: $11 \cdot 10^3$, cioè $\qty{11000}{\ohm}$ ovvero $\qty{11}{\kilo\ohm}$.

[question:EC114]
[question:EC115]
[question:EC116]
[question:EC117]