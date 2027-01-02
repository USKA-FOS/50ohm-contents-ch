%EVT: Info per la revisione: Alcuni contenuti (frequenza di chiamata, telefonia SSB) sono stati spostati qui dal precedente capitolo 2.16. Gli altri contenuti sono nuovi.

<margin>
**Fonte di riferimento:** <br/> Piani di banda della Regione 1 IARU (in inglese) disponibili su [IARU-R1, pagina «Band plans»](https://www.iaru-r1.org/on-the-air/band-plans/)
</margin>

In questa sezione si parla, tra l'altro, dei piani di banda delle due bande radioamatoriali che probabilmente utilizzerai fin dal tuo primo giorno come radioamatore appena diplomato - la banda dei 2 m e la banda dei 70 cm:
- sono spesso utilizzate per collegamenti radio locali e regionali;
- quasi ogni ricetrasmettitore portatile e quasi ogni apparecchio radio installato in un'automobile può trasmettere e ricevere almeno su queste due bande;
- molti relè sono presenti su queste due bande;
- entrambe le bande sono accessibili a tutti i radioamatori, anche a quelli con la licenza Novice.

Per questo vale la pena esaminare più da vicino i relativi piani di banda (cfr. figure [ref:n_iaru_bandplan_2m] e [ref:n_iaru_bandplan_70cm]):

----

<margin>

**Termini:**
- **VHF** sta per *Very High Frequency* e indica la banda di frequenza con lunghezze d'onda da 1 m a 10 m
- **UHF** sta per *Ultra High Frequency* e indica la banda di frequenza con lunghezze d'onda da 10 cm a 1 m.

Queste designazioni sono esaminate più in dettaglio nella sezione [sec:frequenzspektrum].

</margin>

**Frequenze di chiamata**

Nei piani di banda per le bande VHF (banda dei 6 m, 4 m e 2 m) e UHF (banda dei 70 cm, 23 cm e 13 cm) esistono per alcune modalità di radiotelefonia le cosiddette «frequenze di chiamata» (nel piano di banda IARU indicate come «calling»). Nello specifico esistono:

- Radiotelefonia FM (nel piano di banda IARU indicata come «FM calling»)
- Telefonia digitale («digital voice calling»)

La radiotelefonia FM è un metodo di trasmissione analogico. La telefonia digitale riunisce tutti i metodi di trasmissione digitale per la radiotelefonia. La differenza tecnica tra analogico e digitale e tra i diversi metodi di trasmissione sarà trattata più avanti nel corso.

---

<tip>
Se nel prossimo futuro supererai l'esame di radioamatore, dovresti conoscere a memoria le seguenti due **frequenze di chiamata per la radiotelefonia FM**:
- nella banda dei 2 m: 145,500 MHz
- nella banda dei 70 cm: 433,500 MHz
</tip>

Le frequenze di chiamata dovrebbero essere generalmente riservate alle chiamate, cioè una volta stabilita una connessione dopo una chiamata, ci si dovrebbe accordare per un'altra frequenza e continuare il collegamento radio lì. Per farlo è sufficiente passare a una frequenza libera nelle vicinanze di questo segmento di banda, che sia distante almeno una larghezza di banda dalla frequenza di chiamata.

---

<margin>
[photo:102:n_iaru_bandplan_2m:Piano di banda IARU $\qty{2}{\meter}$]

[photo:103:n_iaru_bandplan_70cm:Piano di banda IARU $\qty{70}{\centi\meter}$]
</margin>

**Radiotelefonia SSB senza frequenza di chiamata**

Per un altro metodo di trasmissione, la radiotelefonia SSB analogica, la regolamentazione è leggermente diversa. Qui non è prevista una frequenza di chiamata, ma un «centro di attività» (come appreso nella sezione [sec:iaru_bandplan_2m]). Questo termine è associato a due affermazioni: da un lato, la frequenza indicata non deve essere riservata o rilasciata nuovamente per le chiamate. Dall'altro, questa è la raccomandazione di cercare un interlocutore nelle vicinanze di questa frequenza, sia come stazione chiamante (cioè mi posiziono su una frequenza libera e chiamo CQ) sia come stazione in cerca (cioè esploro questo segmento di banda per sentire se qualcuno chiama CQ e poi gli rispondo).

**Vari segmenti di banda con utilizzo esclusivo**

Tipico dei piani di banda dei 2 m e 70 cm (e in parte anche degli altri piani di banda VHF e UHF) è che ci sono vari segmenti di banda riservati esclusivamente per un utilizzo:

- Comunicazione tramite relè
- Comunicazione tramite satelliti radioamatoriali o satelliti per telecomunicazioni che hanno, tra l'altro, anche un carico utile radioamatoriale.
- Comunicazione spaziale

Per la comunicazione tramite relè (in inglese *repeater*) ci sono due segmenti di banda ciascuno: Nel segmento «repeater output» si dovrebbe solo ascoltare, perché è lì che i relè trasmettono. E nel segmento «repeater input» si dovrebbe trasmettere solo se si vuole comunicare intenzionalmente tramite un relè specifico. Per farlo, bisogna trovarsi nell'area di ricezione di questo relè e conoscere la frequenza di ingresso e, se necessario, il tono subaudio. Tutto ciò è spiegato in dettaglio nella sezione [sec:relaisfunkstellen]. Qualsiasi altra trasmissione è indesiderata.

Per la comunicazione tramite satelliti ci sono segmenti chiamati «satellite uplink», «satellite downlink» o «satellite exclusive». Anche qui si dovrebbero utilizzare queste frequenze solo se si vuole comunicare tramite un satellite specifico e si conoscono le sue frequenze di uplink e downlink, si possiede l'attrezzatura adatta e si conoscono i tempi di sorvolo.

L'area del segmento «Space Communication» è riservata alle stazioni radioamatoriali che si trovano nello spazio (in inglese *space*). Ad esempio, gli astronauti della ISS utilizzano questa banda di frequenza per i collegamenti radioamatoriali.

E anche nelle bande VHF e UHF ci sono occasionalmente segmenti riservati alle beacon. Questo è già stato trattato nella sezione [sec:iaru_bandplan_2m].

<margin>
**Abbreviazione «MGM» nel piano di banda:** <br/> MGM sta per «Machine Generated Mode» (modalità operative generate da macchina) e indica le modalità operative che vengono generate tramite computer nella stazione trasmittente e decodificate tramite computer nella stazione ricevente (Questo computer è collegato all'apparecchio radio, soprattutto nei modelli più vecchi, mentre nei modelli più recenti è spesso integrato nell'apparecchio radio stesso). Esempi tipici di MGM sono le modalità operative RTTY, PSK31, Olivia, MSK144, JT65, FT8, FT4, JTTY, ecc.
</margin>
