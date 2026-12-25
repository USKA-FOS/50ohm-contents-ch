## Problematica

* Comunicare la posizione, ad esempio per misurazioni della distanza
* Non sempre c'è una città nelle vicinanze
* Le coordinate GPS sono troppo lunghe
* Spesso è sufficiente una posizione approssimativa

---

## Locator Maidenhead

<left>
* La superficie terrestre è suddivisa in $\num{18662400}$ caselle
* Una casella corrisponde in Svizzera grossomodo a $\qty{6}{\kilo\meter}\times\qty{5}{\kilo\meter}$
* Queste caselle sono chiamate Subsquares
* A un livello superiore ci sono i Squares e i Fields
</left>
<right>
[photo:4:n_locator_welt:Locator Maidenhead a livello mondiale. Dati cartografici © collaboratori di OpenStreetMap, SRTM. Rappresentazione cartografica © OpenTopoMap (CC-BY-SA)]
</right>

<note>
* prende il nome dalla *città di Maidenhead*, che si trova a ovest di Londra nel Regno Unito.
* Nel 1980 vi si tenne una conferenza tecnica della IARU che riformò il sistema QRA-Locator precedentemente utilizzato.
</note>

---
[photo:1010:n_locator_jn:Il Field JN del sistema Maidenhead Locator. Dati cartografici © collaboratori di OpenStreetMap]

<note>
Sono mostrati i Squares del Field JO
</note>

--- style="font-size: 0.7em;"
## Livelli del locator Maidenhead

| X: Designazione | l: Traduzione | l: Designazione alternativa | c: | c: ad esempio |
| Field | Campo | Campo più grande | AA-RR | JN |
| Square | Quadrato | Campo grande | 00-99 | 36 |
| Subsquare | Sotto-quadrato | Campo piccolo | AA-XX | RW |
[table:n_locator_stufen:I singoli livelli del locator Maidenhead]

<fragment>
Da ciò risulta ad esempio *JN36RW* per il Palazzo federale a Berna
</fragment>
<note>
* Sono possibili campi ancora più piccoli
* [Mappa interattiva](https://f5len.org/tools/locator/)
</note>

---
[question:BE111]
