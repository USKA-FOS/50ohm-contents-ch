* L'HAMNET, la rete riservata ai radioamatori, si basa sul protocollo Internet (IP).
* Per questo motivo è possibile utilizzare l'HAMNET con lo stesso software utilizzato per Internet.
* Nel caso più semplice, si tratta di un browser web.

---

* Il protocollo Internet (IP) assegna indirizzi IP ai computer partecipanti in modo che possano raggiungersi a vicenda.
* Gli indirizzi IP sono scritti come quattro numeri decimali separati da un punto. Esempio: 141.17.5.18
* Ogni numero decimale ha una lunghezza di 8 bit, quindi il numero massimo possibile è 255 (binario: 11111111).

<note>
Esistono le versioni IPv4 e IPv6. Qui ci occupiamo della versione 4.
</note>

---

* Gli indirizzi IP sono suddivisi in una parte di rete e una parte di host.
* Per tutti i computer che si trovano nella stessa rete, l'inizio degli indirizzi IP è lo stesso; questo inizio è chiamato parte di rete.
* La parte di rete ha dimensioni diverse, a seconda di quanti computer (host) devono essere gestiti nella rete.

---

Esempi:

     *10*.100.234.22 (piccola parte di rete, grande parte di host)
     
     *192.168.1*.252 (grande parte di rete, piccola parte di host)
     

---

[picture:699:netzmaske:Indirizzo IPv4 e maschera di sottorete in notazione decimale e binaria]

* Una maschera di sottorete specifica la suddivisione di un indirizzo IP in parte di rete e parte di host, rappresentando tutti i bit della parte di rete come 1.

---

* Ci sono due modi per scriverlo, esempio per una parte di rete di 24:
* 255.255.255.0, che in binario è 11111111.11111111.11111111.00000000.
* La notazione con la barra, ad esempio 192.168.111.90/24

<note>
Il numero dopo la barra indica il numero di bit a 1 nella maschera di sottorete.
</note>

---

[picture:706:netzwerk:Sezione di un'infrastruttura di rete]

* Gli apparecchi di rete possono comunicare direttamente tra loro solo all'interno della propria rete locale.

--- data-transition="none"

[picture:706:netzwerk:Sezione di un'infrastruttura di rete]

* Lo riconoscono dal fatto che dal proprio indirizzo IP e dalla maschera di sottorete risulta la stessa parte di rete del partner.

--- data-transition="none"

[picture:706:netzwerk:Sezione di un'infrastruttura di rete]

* In tutti gli altri casi, inviano i dati a un router. Si tratta di una stazione intermedia che collega due o più reti per inoltrare i pacchetti di dati.

---
[question:EE412]

---
[question:EE414]

---
[question:EE413]
