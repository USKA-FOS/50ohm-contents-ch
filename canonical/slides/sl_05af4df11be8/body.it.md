## Problema

* Comunicare la propria posizione, ad esempio per misurazioni di distanza
* Non sempre c'è una città nelle vicinanze
* Le coordinate GPS sono troppo lunghe
* Spesso è sufficiente una posizione approssimativa

---

## Locator Maidenhead

<left>
* La superficie terrestre è suddivisa in $\num{18662400}$ caselle
* Una casella corrisponde grosso modo in Svizzera a $\qty{6}{\kilo\meter}\times\qty{5}{\kilo\meter}$
* Queste caselle sono chiamate subsquares
* A un livello superiore ci sono i squares e i fields
</left>
<right>
[photo:4:n_locator_welt:Locator Maidenhead a livello mondiale. Dati cartografici © contributori OpenStreetMap, SRTM. Rappresentazione cartografica © OpenTopoMap (CC-BY-SA)]
</right>

<note>
* prende il nome dalla *città di Maidenhead*, situata a ovest di Londra nel Regno Unito.
* Qui si tenne nel 1980 una conferenza tecnica della IARU che riformò il sistema di locator QRA precedentemente utilizzato.
</note>

---
[photo:1010:n_locator_jn:Il field JN del sistema di locator Maidenhead. Dati cartografici © contributori OpenStreetMap]

<note>
Sono mostrati i squares del field JN
</note>

--- style="font-size: 0.7em;"
## Livelli del locator Maidenhead

| X: Denominazione | l: Traduzione | l: Denominazione alternativa | c: | c: Esempio |
| Field | Campo | Campo più grande | AA-RR | JN |
| Square | Quadrato | Campo grande | 00-99 | 36 |
| Subsquare | Sub-quadrato | Campo piccolo | AA-XX | RW |
[table:n_locator_stufen:I singoli livelli del locator Maidenhead]

<fragment>
Da ciò risulta ad esempio *JN36RW* per il Palazzo federale di Berna
</fragment>
<note>
* Sono possibili campi ancora più piccoli
* [Mappa interattiva](https://f5len.org/tools/locator/)
</note>

---
[question:BE111]

