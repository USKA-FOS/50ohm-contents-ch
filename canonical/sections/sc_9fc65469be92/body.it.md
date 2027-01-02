<margin>
[include:hamnet_map]

[photo:1003:hamnet_link_titlis:Posizione dell'impianto Titlis della SWISS-ARTG, Dieter HB9CJD durante la configurazione del collegamento HAMNET verso HB9BA (Weissenstein), un riflettore di 85 cm per 5 GHz]
</margin>

Nel capitolo [sec:linkstrecken] abbiamo appreso le basi dei collegamenti radio e le relative normative dell'UFCOM. Qui si tratta ora concretamente della tecnica di HAMNET.

Un ruolo particolare nell'attività radioamatoriale è svolto da HAMNET – una rete riservata esclusivamente ai radioamatori. HAMNET (Highspeed Amateurradio Multimedia Network) è una rete basata su IP sviluppata e gestita da radioamatori. Nel suo funzionamento assomiglia a Internet, ma utilizza prevalentemente collegamenti radio per la trasmissione dei dati.

Originariamente HAMNET era concepito come sostituto graduale della rete Packet Radio esistente dagli anni '80 e ormai l'ha quasi completamente sostituita. Le veloci connessioni dati tra i singoli punti di accesso e nodi sono realizzate principalmente attraverso le bande delle microonde di 6 cm, 9 cm e 13 cm. L'immagine [ref:hamnet_link_titlis] mostra come sul Titlis venga configurata l'antenna per una tale connessione. Per accedere a HAMNET è necessaria una linea di vista libera verso un nodo HAMNET con accesso utente e un adatto trasmettitore-ricevitore WLAN con antenna direzionale.

---

<margin>
La [*SWISS-ARTG*](https://www.swiss-artg.ch/index.php?id=9) offre ai suoi membri un accesso VPN tramite la cosiddetta [HAMCloud](https://www.swiss-artg.ch/index.php?id=37). Ciò consente l'accesso a HAMNET, anche se non è possibile un accesso diretto via radio.

[Diventa ora membro della SWISS-ARTG!](https://www.swiss-artg.ch/index.php?id=11)
</margin>

Si può utilizzare HAMNET proprio come Internet, nel caso più semplice con un browser web. Ciò è possibile perché il cosiddetto protocollo Internet (IP) e tutto ciò che vi si basa può essere utilizzato anche per scopi diversi da Internet.

[question:EE414]

HAMNET, proprio come Internet, è un insieme di molte reti singole. Se due partecipanti non possono raggiungersi direttamente, i pacchetti di dati vengono instradati di conseguenza attraverso altri nodi.

[question:EE412]

In strutture così grandi si crea ordine numerando tutti i computer. I numeri dei partecipanti si chiamano indirizzi IP. Esistono le versioni IPv4 e IPv6. Per il nostro hobby di solito è sufficiente occuparsi della versione più semplice, la 4.

---

Gli indirizzi IPv4 sono numeri binari con una lunghezza di 32 bit. Si scrivono quattro numeri decimali, ognuno dei quali rappresenta 8 bit, con punti tra di loro. Il numero più grande possibile è 255, corrispondente al numero binario 11111111.

Per tutti i computer che si trovano nella stessa rete, l'inizio degli indirizzi IP è uguale. Questa parte di rete ha una lunghezza variabile. Le reti grandi hanno bisogno di molti dei 32 bit per numerare i loro computer nella parte cosiddetta host alla fine. Per questo utilizzano una parte di rete più corta. Per le reti piccole è esattamente il contrario.

La lunghezza della parte di rete si indica più semplicemente con una barra dopo l'indirizzo IP. 141.17.5.18/24 significa, ad esempio, che la parte di rete è lunga 24 bit. Per tutti i computer nella stessa rete, l'indirizzo inizia con 141.17.5. Per numerare tutte le stazioni rimangono solo 8 dei 32 bit. Si tratta quindi di una rete relativamente piccola.

<indepth>
*Classless Inter-Domain Routing (CIDR)*

La notazione con la barra, ad esempio /24, appartiene al metodo CIDR. In passato esistevano solo tre dimensioni fisse di rete, le classi A (/8), B (/16) e C (/24). Per 300 computer una rete di classe C era troppo piccola e una di classe B con circa 65'000 indirizzi era troppo grande.

Dal 1993 la parte di rete può avere una lunghezza arbitraria. Ogni bit aggiuntivo dimezza il numero di indirizzi: una rete /24 ha 256 indirizzi, una /25 ne ha 128 e una /26 ne ha 64. Di solito due di questi sono riservati.

Inoltre, reti adiacenti possono essere aggregate: da 141.17.4.0/24 e 141.17.5.0/24 si ottiene 141.17.4.0/23. I router remoti necessitano quindi di una sola voce invece di due.

Tuttavia si sentono ancora le vecchie denominazioni, soprattutto «classe C» per una rete /24.
</indepth>

---

La maggior parte dei dispositivi di rete richiede un'altra notazione, cioè la maschera di sottorete (vedi figura [ref:netzmaske]). Sono 32 bit nella stessa notazione degli indirizzi IP. I bit che rappresentano la parte di rete sono contrassegnati con un 1 e i bit della parte host con uno 0. La maschera di sottorete inizia quindi con tanti uno quanti sono i bit della parte di rete. Il resto viene riempito con zeri. Le reti domestiche e le piccole reti aziendali utilizzano quasi sempre la maschera di sottorete 255.255.255.0, che significa la stessa cosa di /24.

I dispositivi di rete possono comunicare direttamente tra loro solo all'interno della propria rete locale. Lo riconoscono dal fatto che dalla propria combinazione di indirizzo IP e maschera di sottorete risulta la stessa parte di rete del partner. In tutti gli altri casi inviano i dati a un router. Questa è una stazione intermedia che collega due o più reti. Se un apparecchio è collegato direttamente a più reti, ha un proprio indirizzo IP in ciascuna. La figura [ref:netzwerk] mostra un esempio: il router di sinistra collega la rete interna con la rete dei server. Nella rete interna ha l'indirizzo 10.33.0.1, nella rete dei server l'indirizzo 141.17.5.18.

<margin>
[picture:699:netzmaske:Indirizzo IPv4 e maschera di sottorete in notazione decimale e binaria]
</margin>

<margin>
[picture:706:netzwerk:Sezione di un'infrastruttura di rete]
</margin>

Tutti i partecipanti di una rete dovrebbero poter utilizzare il router quasi simultaneamente. Pertanto nelle reti IP non vengono stabilite linee dedicate. Invece, i computer suddividono tutti i flussi di dati in pacchetti, cioè in brevi segmenti. L'inoltro di questi singoli pacchetti si chiama commutazione di pacchetto.

[question:EE413]
