<margin>
[picture:542:n_digital_voice_repeaternetwork:Rete di relè per la voce digitale: relè DB0FZ con connessione Internet, hotspot DN9YI e relè DB0HOB con collegamento radio direzionale verso DB0FZ]
</margin>

Anche la voce può essere trasmessa in digitale, ad esempio con i metodi di trasmissione DMR, D-Star, C4FM e M17. Questo può avvenire, a seconda del metodo, con un computer o anche con un apparecchio radio adatto allo scopo. In questo modo è possibile comunicare tramite relè VHF o UHF collegati in rete con radioamatori di tutto il mondo. Se due o più relè sono collegati in rete, le trasmissioni ricevute da uno dei relè possono essere inoltrate tramite una rete, ad esempio HAMNET o Internet, e ritrasmesse su altre stazioni collegate. Per ottenere l'accesso a una tale rete di relè, è possibile gestire anche a casa un cosiddetto hotspot. Un hotspot può essere utilizzato solo sotto supervisione, cioè deve essere spento quando non si è sul posto, a meno che non sia registrato presso l'UFCOM come stazione telecomandata. Sulle onde corte, le connessioni vocali digitali sono stabilite principalmente in modo diretto, ad esempio con FreeDV.

<webmargin>
| l: Abbreviazione | X: Metodo di trasmissione |
| D-STAR | Digital Smart Technologies for Amateur Radio |
| C4FM | Continuous 4-level frequency modulation |
| DMR | Digital Mobile Radio |
| M17 | Metodo di trasmissione open-source |
[table:n_dv_uebertragungsverfahren:Metodi di trasmissione frequentemente utilizzati per la radiotelefonia digitale]
</webmargin>

[question:NE404]

---

Nella trasmissione vocale digitale, i segnali vocali vengono convertiti in un flusso di dati prima della trasmissione. Più di questi flussi di dati possono anche essere trasmessi in una sequenza periodica che si alterna rapidamente. Questo si chiama TDMA (Time Division Multiple Access) o multiplazione a divisione di tempo. In questo modo, due o più connessioni vocali utilizzano praticamente la stessa frequenza contemporaneamente. Per un apparecchio radio, ciò significa che, quando il tasto PTT è premuto, deve commutare rapidamente e continuamente tra modalità di trasmissione e ricezione per non perdere il ritmo.

<margin>
[picture:474:n_digital_voice_tdma:TDMA con tre connessioni su una frequenza]
</margin>

<tip>
La maggior parte degli amplificatori di potenza esterni non può commutare tra trasmissione e ricezione così rapidamente come sarebbe necessario per il TDMA. Pertanto, per DMR e altri metodi che utilizzano time slot, possono essere utilizzati solo amplificatori di potenza adatti a questo scopo. Altrimenti, la frequenza viene occupata non solo durante il proprio time slot. Questo può disturbare le trasmissioni di altre stazioni sulla stessa frequenza.
</tip>

[question:NE403]

---

A differenza delle trasmissioni analogiche, per le quali di solito è necessario conoscere solo la frequenza e il tipo di modulazione per stabilire una connessione con un altro partecipante, per la voce digitale spesso devono essere considerate più impostazioni, ad esempio il gruppo vocale, la stanza o il riflettore per collegare i relè o lo slot temporale TDMA da utilizzare.

<indepth>
A seconda del metodo, può esserci anche una serie di altre impostazioni, ad esempio in DMR il codice colore, con il quale più gruppi di utenti possono condividere una frequenza senza ascoltarsi a vicenda. Tali parametri devono essere impostati correttamente sull'apparecchio prima dell'inizio di una connessione affinché questa possa stabilirsi.
</indepth>

[question:NE402]

Oltre alla radiotelefonia FM, sui ricetrasmettitori portatili VHF/UHF e sui relè vengono spesso utilizzati anche i metodi digitali DMR, D-Star o C4FM.

[question:NE307]

% Tabelle ausgeblendet: Im Text wird nicht darauf eingegangen und sie ist nicht vollständig.
%<webmargin>
%| l: Verfahren | l: Eigene Kennung | l: Gruppenruf | l: Direktruf | X: Sonstige |
%| M17 | Rufzeichen | - | Rufzeichen | Channel Access Number (CAN), Übertragungsrate (1600 oder 3200 Bit/s) |
%| FreeDV | - | - | - | Mode (1600, 700C, 700D, 700E, 2020) |
%| DMR | DMR-ID | Talkgroup | DMR-ID | Color-Code (1 bis 4, im Amateurfunk meist 1), Zeitschlitz (TS 1 oder TS 2) |
%| C4FM | Rufzeichen | Reflektor | - | |
%| D-Star | Rufzeichen | ? | ? | |
%[table:n_digital_voice_verfahren:Verfahren für Digital Voice und mögliche Einstellungen]
%</webmargin>

<latexonly>
\newpage
</latexonly>
