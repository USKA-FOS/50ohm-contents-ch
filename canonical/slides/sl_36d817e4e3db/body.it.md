## Caratteristiche di controllo

<left>
[picture:804:mischer_linear_vs_nichtlinear:Resistenza lineare e diodo non lineare]
Le caratteristiche di controllo possono essere lineari o non lineari
</left>
<right>
* Nella regione lineare non si verificano distorsioni
* Comportamento matematico come in un'addizione
</right>

---
### Regione non lineare

* Nella regione non lineare il segnale di ingresso viene distorto dalla caratteristica di controllo
* Comportamento matematico come in una moltiplicazione
* Pertanto, nella regione non lineare avviene sempre un processo di miscelazione
* I prodotti di miscelazione generano sempre frequenze aggiuntive nel segnale di uscita

---
[question:AF212]
--- style="font-size: smaller;"
## Mixer ad anello

<left>
[picture:805:mischer_ringmischer:Miscelatore bilanciato, mixer ad anello o anche modulatore ad anello]
</left>
<right>
* All'uscita di un mixer deve apparire solo il prodotto di miscelazione
* I prodotti di miscelazione indesiderati e i segnali di ingresso devono essere soppressi al massimo
* 4 diodi in configurazione ad anello
* L'oscillatore su $U_2$ porta sempre due diodi in conduzione
* $U_1$ raggiunge l'uscita alternativamente in modo diretto e con polarità invertita (invertitore di polarità)
</right>
<note>
Non confondere con il circuito a ponte!
</note>

--- style="font-size: smaller;"
[include:applet_ringmodulator]

<note>
* L'applet mostra separatamente entrambi gli stati di commutazione del modulatore ad anello
* Tensioni di soglia dei diodi trascurate, trasformatore assunto 1:1
* Per $U_2$ si assume una tensione rettangolare, la commutazione è netta
* Un filtro d'uscita deve successivamente filtrare le alte frequenze così generate
</note>

---
[question:AF213]
---
[question:AF214]
