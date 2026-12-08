In questo capitolo vengono trattati i fondamenti sui collegamenti fissi e le relative normative per il funzionamento. Un trattamento esteso degli aspetti tecnici avviene nel capitolo [sec:paketvermittelte_netzwerke].

Un collegamento fisso è un collegamento radio stabilito in modo permanente, che serve per interconnettere stazioni radioamatoriali, ad esempio relè, digipeater o nodi HAMNET. I collegamenti fissi possono essere parte di impianti radioamatoriali non presidiati. Il funzionamento di tali impianti deve essere comunicato all'UFCOM secondo le [normative](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk) vigenti. Per un impianto radioamatoriale non presidiato è necessario un nominativo radioamatoriale della categoria HB9. Il responsabile tecnico deve essere permanentemente raggiungibile durante il funzionamento. L'immagine [ref:n_linkstrecken_HB9AK-14] mostra un sistema di antenne sul Titlis a 2992 metri sul livello del mare. In tali ubicazioni, come nell'immagine [ref:n_linkstrecken_HB9AK], prevalgono condizioni meteorologiche impegnative. Un allineamento preciso e stabile verso la stazione corrispondente da raggiungere viene preparato nell'immagine [ref:n_linkstrecken_HB9].

<margin>
%[photo:127:n_linkstrecken_db0fc:Lavori di manutenzione al nodo HAMNET DB0FC, in primo piano l'antenna direzionale %per il collegamento fisso a DB0BWL]
%
[photo:1001:n_linkstrecken_HB9AK-14:Sede Titlis impianto della SWISS-ARTG, esperimenti con antenne da 10 m; sopra Peter HB9PAE, sotto Martin HB9AUR]

[photo:1002:n_linkstrecken_HB9AK:Le installazioni in alta montagna devono resistere a condizioni ambientali severe]

[photo:1003:n_linkstrecken_HB9:Sede Titlis impianto della SWISS-ARTG, Dieter HB9CJD durante l'impostazione del collegamento HAMNET verso HB9BA (Weissenstein), uno specchio di 85 cm per 5 GHz]
</margin>

%TODO ARK: nel testo fare riferimento alle immagini!
%TODO ARK: Nell'immagine del Titlis, 1001, tagliare il bordo nero sinistro!
%TODO ARK: Spostare una delle immagini nella sezione 16.11 Reti a commutazione di pacchetto!

<law>
- Le «Spiegazioni dettagliate sul servizio di radioamatore» si trovano nel [Foglio informativo sul radioamatoriale](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk) dell'UFCOM.

- Link diretto per la comunicazione delle cosiddette «Utilizzazioni di frequenza speciali» all'UFCOM in [eGov](https://www.egov.swiss/de/amateurfunk/spezielle-frequenznutzung-detail)

</law>

I collegamenti fissi possono trasmettere dati digitali o fungere da ponte analogico tra relè. I collegamenti fissi operano frequentemente nella regione dei $\unit{\giga\hertz}$ dello spettro radioamatoriale. Più collegamenti fissi interconnessi possono ad esempio costituire l'HAMNET (Highspeed Amateurradio Multimedia NETwork), una rete IP di dati gestita da radioamatori.

[question:NE405]

<indepth>
*Calcolo del collegamento*

Con un [strumento di calcolo del collegamento](http://ham.remote-area.net/linktool/index.php) è possibile valutare se un collegamento radio direzionale tra due sedi è tecnicamente fattibile. Tiene conto, tra l'altro, di frequenza, distanza, potenza di trasmissione, guadagni delle antenne, perdite del cavo e del *profilo del terreno* tra le sedi. Lo strumento calcola, tra l'altro, l'attenuazione nello spazio libero, la potenza ricevuta e la riserva del collegamento, supportando così la pianificazione di collegamenti radio direzionali e HAMNET.

Per un collegamento radio direzionale affidabile, oltre alla linea di vista diretta, è importante anche una zona di Fresnel il più possibile libera. La zona di Fresnel indica un'area spaziale attorno alla linea di collegamento diretta, in cui gli ostacoli possono compromettere la trasmissione radio per diffrazione e attenuazione aggiuntiva.
</indepth>

% Modifiche
% Echolink rimosso, appartiene ai relè.
% Descrizioni per i link create o integrate
% Strumento di calcolo del collegamento descritto, a cosa serve.
