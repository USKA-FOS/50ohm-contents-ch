In questo capitolo vengono trattate le basi dei collegamenti punto a punto e le relative normative per il loro funzionamento. Un trattamento approfondito degli aspetti tecnici si trova nel capitolo [sec:paketvermittelte_netzwerke].

Un collegamento punto a punto è un collegamento radio fisso, utilizzato per interconnettere stazioni radioamatoriali, ad esempio ripetitori, digipeater o nodi HAMNET. I collegamenti punto a punto possono far parte di impianti radioamatoriali non presidiati. L'esercizio di tali impianti deve essere notificato all'UFCOM secondo le [normative](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk) vigenti. In Svizzera, gli impianti radioamatoriali non presidiati possono essere gestiti solo da associazioni di radioamatori. Per questo è necessario un nominativo radioamatoriale di categoria HB9. Il responsabile tecnico deve essere permanentemente raggiungibile durante il funzionamento. L'immagine [ref:n_linkstrecken_HB9AK-14] mostra un sistema di antenne sul Titlis a 2992 metri sul livello del mare. In posizioni come quella nell'immagine [ref:n_linkstrecken_HB9AK] prevalgono condizioni meteorologiche impegnative. Le antenne devono inoltre essere orientate con precisione e stabilità verso la stazione corrispondente.

<margin>
%[photo:127:n_linkstrecken_db0fc:Operazioni di manutenzione sul nodo HAMNET DB0FC, in primo piano l'antenna direzionale %per il collegamento punto a punto verso DB0BWL]
%
[photo:1001:n_linkstrecken_HB9AK-14:Posizione Titlis impianto della SWISS-ARTG, esperimenti con antenne da 10 m; sopra Peter HB9PAE, sotto Martin HB9AUR]

[photo:1002:n_linkstrecken_HB9AK:Gli impianti in alta montagna devono resistere a condizioni ambientali severe]
</margin>

<law>
- Si trovano «Spiegazioni dettagliate sul servizio di radioamatore» nel [Foglio informativo sul radioamatore](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk) dell'UFCOM.

- Link diretto all'eGov per la notifica dei cosiddetti [«Utilizzi speciali di frequenza»](https://www.egov.swiss/de/amateurfunk/spezielle-frequenznutzung-detail)

</law>
%EXR: nel foglio informativo i collegamenti punto a punto non sono menzionati specificamente. Solo gli Echolink (questi sono stati spostati a "Relais"). EXR cerca di inserire i collegamenti punto a punto nel foglio informativo.


I collegamenti punto a punto possono trasmettere dati digitali o fungere da ponte analogico tra ripetitori. I collegamenti punto a punto operano spesso nella banda dei $\unit{\giga\hertz}$ dello spettro radioamatoriale. Più collegamenti punto a punto interconnessi possono, ad esempio, costituire HAMNET (Highspeed Amateurradio Multimedia NETwork), una rete IP gestita da radioamatori.

[question:NE405]

<indepth>
*Calcolo del collegamento*

Con un [tool di calcolo del collegamento](http://ham.remote-area.net/linktool/index.php) è possibile valutare se un collegamento radio direzionale tra due posizioni è tecnicamente fattibile. Tiene conto, tra l'altro, della frequenza, della distanza, della potenza di trasmissione, dei guadagni d'antenna, delle perdite del cavo e del *profilo del terreno* tra le posizioni. Il tool calcola, tra l'altro, l'attenuazione nello spazio libero, la potenza ricevuta e la riserva di collegamento, supportando così la pianificazione di collegamenti radio direzionali e HAMNET.

Per un collegamento radio direzionale affidabile, oltre alla linea di vista diretta, è importante anche una zona di Fresnel il più possibile libera. La zona di Fresnel indica un'area spaziale attorno alla linea di collegamento diretta, in cui gli ostacoli possono compromettere la trasmissione radio tramite diffrazione e attenuazione aggiuntiva.
</indepth>

% Modifiche ARK
% Echolink rimosso, appartiene a Relais.
% Descrizioni per i link create o integrate
% Tool di calcolo del collegamento descritto, a cosa serve.
