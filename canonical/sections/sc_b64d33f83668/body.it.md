Un relè consente una portata maggiore di quanto spesso sia possibile con una connessione diretta tra due stazioni radioamatoriali. I relè sono solitamente installati in posizioni esposte, ad esempio su vette di montagna, grattacieli, campanili e altre torri. Ci sono anche relè su satelliti che orbitano intorno alla terra. 

Se, ad esempio, c'è una montagna tra due stazioni radio, è impossibile trasmettere attraverso la montagna. Un relè sulla vetta della montagna consente comunque di stabilire una connessione, poiché entrambe le stazioni possono raggiungere direttamente il relè.

<margin>
[picture:648:n_relaisfunkstellen_aufbau:Rappresentazione schematica di una stazione relè con utenti]
</margin>

La struttura e la funzione di un relè terrestre sono rappresentate schematicamente nell'immagine [ref:n_relaisfunkstellen_aufbau]. La trasmissione e la ricezione avvengono su frequenze diverse. L'esempio numerico proviene dal relè sull'Üetliberg ZH.

---

<law>
Link diretto a eGov per la [pagina di segnalazione](https://www.egov.swiss/de/amateurfunk/spezielle-frequenznutzung-detail)

Opuscolo sul radioamatoriale dell'UFCOM; Capitolo 1.3: [Esercizio di stazioni non presidiate](https://www.bakom.admin.ch/dam/de/sd-web/o7l5gAQXyfUB/Merkblatt%20Amateurfunk_DE.pdf#page=4) (Pagina 4)

VNF, [Art. 44](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_44) cpv. 2: Le stazioni radioamatoriali non presidiate possono essere messe in servizio solo da associazioni radioamatoriali.
</law>

In Svizzera solo le associazioni radioamatoriali possono gestire dei relè, perché solo loro possono gestire stazioni non presidiate.

Le associazioni radioamatoriali che desiderano installare una stazione non presidiata sono soggette all'obbligo di notifica all'UFCOM (registrazione). Questa deve essere ottenuta dall'UFCOM prima della messa in servizio.
Per garantire un utilizzo della frequenza senza interferenze per l'impianto non presidiato, si consiglia di effettuare preventivamente una coordinazione delle frequenze. A tal fine, l'associazione può rivolgersi all'USKA (contatto: [qrg@uska.ch](mailto:qrg@uska.ch)), che la supporterà su base volontaria. Successivamente, può effettuare la notifica all'UFCOM tramite il portale eGov.
% Dovrebbe questo andare sulla "pagina informativa introduttiva" fernbediente_automatische_stationen?
[question:VN007]



%Il nominativo di un relè inizia di solito con DB0, DM0 o DO0 secondo il [piano dei nominativi](https://50ohm.de/rzp).

%TODO: elveticizzare il piano dei nominativi - se esiste

%La definizione ufficiale dei ripetitori è un po' più arida: *«Stazione relè»: una stazione radioamatoriale telecomandata (anche su satelliti) che trasmette a distanza emissioni radioamatoriali ricevute, loro parti o altri segnali immessi o memorizzati, e serve ad aumentare la raggiungibilità delle stazioni radioamatoriali.*
%La seguente domanda su questa definizione può essere risolta bene anche per esclusione, se si sa quanto segue:
%* I relè non sono gestiti con nominativi personali.
%* I relè di solito non sono costantemente presidiati.
%* I relè non devono necessariamente essere gestiti in posizioni geograficamente esposte.
%[question:VD118]
% c'è una base giuridica HB per questo?

---
% ARK: verificato con gli archivi dell'elenco dei relè USKA (tabella del 17.12.2026).
I relè sono anche chiamati ripetitori o stazioni relè. Si possono riconoscere dal fatto che trasmettono regolarmente il loro nominativo, ad esempio HB9UF per il relè sull'Üetliberg.

Un relè riceve sulla sua frequenza di ingresso il segnale di una stazione radioamatoriale e lo ritrasmette simultaneamente sulla sua frequenza di uscita. Affinché il trasmettitore del relè non interferisca con il proprio ricevitore, le frequenze di trasmissione e di ricezione sono generalmente diverse. La differenza tra la frequenza di trasmissione e quella di ricezione si chiama offset di frequenza o semplicemente offset. Gli offset comunemente usati in Svizzera si trovano nella tabella [ref:n_relaisfunkstellen_ablage].

<margin>
| r: Banda | X: Offset |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{6}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ o $\qty{35}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Offset di frequenza]
</margin>

Ad esempio, le frequenze del relè HB9UF da $\qty{70}{\centi\meter}$ sul Pilatus sono indicate così:
* Frequenza di ingresso: $\qty{431,200}{\mega\hertz}$
* Offset: $\qty{-7,600}{\mega\hertz}$
* Frequenza di uscita: $\qty{438,800}{\mega\hertz}$

[question:BE401]
[question:BE402]
[question:BE403]

<indepth>
Alcuni relè funzionano anche nel cosiddetto *funzionamento crossband*. Ciò significa: una stazione trasmette e riceve su una banda (ad esempio $\qty{70}{\centi\meter}$), un'altra stazione sullo stesso relè, ma su un'altra banda (ad esempio $\qty{2}{\meter}$). Il controllo del relè media le conversazioni sulle due bande. Può anche avvenire una conversione del tipo di emissione, ad esempio da SSB a FM.
</indepth>

Un relè che trasmette dati anziché voce è chiamato digipeater. Un digipeater è in grado di ricevere e ritrasmettere pacchetti di dati. La particolarità qui è che l'emissione può avvenire solo in parte o in modo ritardato. Allo stesso modo, i pacchetti di dati possono essere ripetuti o singoli campi di dati possono essere modificati.

[question:NF118]

---

<margin>
L'immagine mostra il montaggio di un'antenna di uplink sul campus di Windisch per il relè Pilatus del [gruppo UHF](https://hb9uf.ch) dell'USKA.

[photo:1000:nea_linkstrecken_antenne_Pilatus:Manutenzione sul campus di Windisch, HB9DWW e HB9ZGF durante il montaggio dell'antenna di uplink «Echolink» per il relè Pilatus]
</margin>


Prima di poter iniziare a operare tramite un relè, è necessario conoscerne le caratteristiche tecniche e i parametri. Per alcuni relè, oltre alla frequenza, sono necessarie ulteriori impostazioni sul proprio trasmettitore-ricevitore per garantire un funzionamento senza interferenze. Oltre alla FM analogica (modulazione di frequenza), vengono utilizzati anche metodi digitali, come DMR e D-Star, per la trasmissione vocale.

Affinché un relè FM non venga attivato da interferenze, di solito risponde solo a segnali con un tono specifico. Per questo esistono due metodi:
* *Sottotono (CTCSS)* [index:CTCSS]: Il tuo apparecchio radio trasmette per tutta la durata dell'emissione un tono basso, appena udibile. I relè HB9UF sull'Üetliberg e sul Pilatus richiedono $\qty{71,9}{\hertz}$. Se il sottotono manca o è impostato in modo errato, il relè rimane silenzioso.
* *Chiamata tonale* [index:Tonruf]: All'inizio trasmetti brevemente un tono udibile di $\qty{1750}{\hertz}$, solitamente tramite un tasto dedicato. Questo metodo è ancora utilizzato da pochi relè in Svizzera.

Alcuni relè, ad esempio quelli di HB9UF, trasmettono anche loro stessi il sottotono. Quindi puoi attivare il *squelch tonale* [index:Tonsquelch] sul tuo apparecchio radio (visualizzazione ad es. *TSQ*): l'altoparlante si apre solo quando viene ricevuto il sottotono corretto. In questo modo non sentirai interferenze e altre stazioni sulla stessa frequenza.

%<tip>
%Le informazioni sui relè, i loro parametri tecnici e le loro particolarità si possono ottenere dalla sezione DARC più vicina, dalla persona responsabile del relè o da Internet.
%</tip>
<tip>
Le frequenze, i toni, le modalità operative e le spaziature dei canali dei relè svizzeri si trovano nella [lista dei relè dell'USKA](https://uska.ch/de/funkamateure/repeater-liste-und-bandplaene/hb-voice-repeater-list/).
</tip>

[question:NE309]
[question:NE308]

Un'impostazione importante è la larghezza di banda del canale in modalità FM. Ricordiamo: la larghezza di banda indica quanto «spazio» occupa l'emissione nello spettro di frequenza. Qui, da un lato, c'è il Wide-FM per una spaziatura dei canali di $\qty{25}{\kilo\hertz}$. Viene visualizzato sul display, ad esempio, come *FM-W*. Dall'altro lato, c'è il FM a banda stretta (Narrow-FM), progettato per una spaziatura dei canali di soli $\qty{12,5}{\kilo\hertz}$ e rappresentato, ad esempio, sull'apparecchio radio come *FM-N*. In Svizzera, entrambe le spaziature dei canali sono diffuse. I relè con $\qty{12,5}{\kilo\hertz}$ non apprezzano affatto che i segnali siano troppo larghi. Infatti, ciò può causare segnali distorti e disturbare le frequenze dei relè adiacenti.

Viceversa, con un relè a spaziatura dei canali di $\qty{25}{\kilo\hertz}$ non dovresti impostare il FM a banda stretta. La deviazione del tuo segnale sarebbe altrimenti troppo bassa e saresti udito solo debolmente. Inoltre, il tuo apparecchio radio potrebbe riprodurre in modo distorto l'emissione del relè.

[question:BE407]
[question:BE417]

% ARK: Regola dal regolamento tedesco, non presente nella VNF, VVNF e nel foglio informativo dell'UFCOM.
%L'operazione radio tramite stazioni radioamatoriali telecomandate deve essere consentita in linea di principio a tutti i radioamatori con nominativo assegnato. Tuttavia, per garantire un funzionamento senza interferenze, l'operatore può escludere altri radioamatori dall'utilizzo della stazione radioamatoriale.
%La BNetzA deve essere informata di ciò.

Nell'operazione radio tramite stazioni relè, i passaggi dovrebbero essere il più brevi possibile, in modo che le stazioni mobili e portatili possano utilizzare il relè più facilmente, soprattutto se si trovano nell'area di ricezione solo per breve tempo. Tra un passaggio e l'altro, si dovrebbe fare una pausa per dare ad altre stazioni la possibilità di segnalarsi.

[question:BE406]
[question:BE404]

Con l'immissione simultanea di voce di due stazioni diverse, l'emissione del relè viene disturbata fino all'illegibilità. Per evitare questo cosiddetto *raddoppio*, dovrebbe sempre avvenire un corretto passaggio di parola tra gli utenti del ripetitore. Ciò significa anche iniziare la trasmissione solo quando la stazione precedente ha terminato la sua emissione.

---

% ------------------------------
%YPA: Incarico a EVT: spiegare la marginale approfondita su Consegna ordinaria

%EVT: Ho creato il testo per questo. Tuttavia, è troppo lungo per una marginale (2860 caratteri inclusi spazi).

%YPA: In questo caso, creare una sezione dedicata nel capitolo 18. Fare riferimento a questa in 4.9. Implementazione solo a gennaio. Aprire una issue per questo.

%EVT: Issue #133 aperta: https://github.com/USKA-FOS/50ohm-contents-ch/issues/133
% ------------------------------

[question:NE310]
[question:BE405]


C'è una particolarità nella valutazione di un collegamento radio tramite una stazione ripetitrice. Poiché l'intensità del segnale con cui si riceve il corrispondente radio è l'intensità del segnale della stazione ripetitrice e non quella del corrispondente radio, si omette di indicarla. Nel rapporto si valuta solo la leggibilità (R).

---

<indepth>
**Rapporto corretto per i collegamenti radio tramite relè** <br/> In un collegamento radio diretto in fonia fornisco un rapporto RS (ad es. 59). Se lo stesso collegamento radio avviene tramite relè, non posso valutare l'intensità del segnale del mio interlocutore, poiché non ricevo l'emissione originale del mio interlocutore, ma la ritrasmissione del relè. Pertanto, si può fare solo un'affermazione sulla comprensibilità del segnale in arrivo. Il rapporto si limita alla R nel rapporto RST: «Il tuo rapporto: R = 5». Con «R=5» entra anche nel log e sulla cartolina QSL. Chi vuole può aggiungere oralmente (senza inserimento nel campo RST nel log e sulla cartolina QSL): «... e il relè lo ricevo con S = 9».
</indepth>

[question:BE408]


%Nell'allegato 1 dell'AFuV, già discusso, si trovano anche le specifiche per le potenze di trasmissione delle stazioni ripetitrici. Al di sopra dei 30 MHz, una stazione che opera automaticamente può funzionare con un massimo di 50 W ERP.
%[question:VD503]
% Esiste una base giuridica HB?

% Titolo di stazione ripetitrice cambiato in ripetitore.
% Altre occorrenze di stazione ripetitrice cambiate in ripetitore.
% TODO inserito per l'elvetizzazione del piano dei segnali di chiamata.
%YPA: Tutto ciò che sembra riferito alla Germania o simile disattivato (%)
%ARK ha controllato che tutto ciò che è visibile sia corretto. I dettagli saranno elaborati successivamente (stato 31.12.26, 17.10)
