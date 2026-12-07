%ARK: Grundhelvetisierung überprüft, Fragen abgeglichen

## Funzionamento remoto di stazioni radio

* È composto da più blocchi funzionali  
* I dispositivi moderni integrano parzialmente più blocchi  
* Separazione tra operatore e sito remoto  

---

### Schema a blocchi di una stazione remota

<left>
[picture:501:a_remotebetrieb:Schema a blocchi funzionamento remoto]
</left>
<right>
* Rappresentazione logica dei blocchi funzionali  
* Controllo, connessione di rete, interfaccia remota  
* Trasmettitore-ricevitore e dispositivi collegati  
</right>

---

#### Computer e pannello di controllo dell'operatore (Blocco 1)

<left>
[picture:501:a_remotebetrieb:Schema a blocchi funzionamento remoto]
</left>
<right>
* Converte segnali audio e di comando in pacchetti di rete  
* I segnali ricevuti vengono resi udibili e visibili  
</right>

---

#### Rete

<left>
[picture:501:a_remotebetrieb:Schema a blocchi funzionamento remoto]
</left>
<right>
* Collega l'operatore al sito remoto  
* È possibile utilizzare Internet  
</right>

---

#### Interfaccia remota presso il sito remoto (Blocco 2)

<left>
[picture:501:a_remotebetrieb:Schema a blocchi funzionamento remoto]
</left>
<right>
* Trasforma i pacchetti di rete in segnali di controllo e audio  
* Trasmette i segnali audio ricevuti all'operatore  
</right>

---

#### Trasmettitore-ricevitore/Amplificatore/Tuner/Rotore d’antenna (Blocco 3)

<left>
[picture:501:a_remotebetrieb:Schema a blocchi funzionamento remoto]
</left>
<right>
* Vengono controllati tramite l'interfaccia remota  
* Il feedback dei comandi di controllo avviene attraverso la rete  
</right>

---

[question:AF701]

---

[question:AF702]

---

[question:AF704]

---

[question:AF703]

---

[question:AF705]

---

### Ritardi nel funzionamento remoto

* I tempi di rete e di elaborazione causano latenze  
* La codifica e decodifica dei segnali audio provocano ritardi  
* Deve essere considerato durante l'attività radio  

---

[question:AF709]

---

[question:AF710]

---

### Watchdog per il monitoraggio della stazione remota

* Previene uno stato incontrollato in caso di interruzione della connessione  
* Scambio regolare di pacchetti di dati tra stazione e operatore  
* In assenza di risposta, il trasmettitore-ricevitore passa a uno stato sicuro  

---

[question:AF708]

---

### Spegnimento remoto dell'alimentazione elettrica

* Il trasmettitore-ricevitore può entrare in uno stato indefinito  
* La tensione di alimentazione dovrebbe essere disattivabile da remoto  
* Soluzione: presa IP per il controllo tramite rete  

---

[question:AF707]

---

### Interferenze causate dal trasmettitore-ricevitore

* La stazione remota può essere disturbata dai propri segnali  
* Sono necessarie misure appropriate di soppressione delle interferenze  

---

[question:AF706]
