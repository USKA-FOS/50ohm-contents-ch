<margin>
[picture:542:n_digital_voice_repeaternetwork:Relaisnetzwerk per Digital Voice: Relè DB0FZ con connessione Internet, Hotspot DN9YI e Relè DB0HOB con collegamento radio a DB0FZ]
</margin>

Anche la voce può essere trasmessa digitalmente, ad esempio con i metodi di trasmissione DMR, D-Star, C4FM e M17. Questo può essere fatto, a seconda del metodo, con un computer o con un apparecchio radio adatto allo scopo. In questo modo, tramite relè VHF o UHF collegati in rete, è possibile comunicare con radioamatori di tutto il mondo. Se due o più relè sono collegati in rete, le trasmissioni ricevute da uno dei relè possono essere inoltrate attraverso una rete, ad esempio HAMNET o Internet, e ritrasmesse su altre stazioni collegate. Per ottenere l'accesso a una tale rete di relè, è possibile gestire anche a casa un cosiddetto hotspot. Fintanto che non è disponibile un'autorizzazione corrispondente per una stazione telecomandata, un hotspot può essere utilizzato solo come stazione presidiata, cioè il trasmettitore deve essere spento quando non è sorvegliato sul posto. Sulle onde corte, le connessioni vocali digitali sono stabilite principalmente in modo diretto, ad esempio con FreeDV.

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

Nella trasmissione vocale digitale, i segnali vocali vengono convertiti in un flusso di dati prima della trasmissione. Più flussi di dati di questo tipo possono anche essere trasmessi in sequenza periodica e rapidamente alternata. Questo si chiama TDMA (Time Division Multiple Access) o multiplazione a divisione di tempo. In questo modo, due o più connessioni vocali utilizzano praticamente contemporaneamente la stessa frequenza. Per un apparecchio radio, ciò significa che, con il tasto PTT premuto, deve commutare rapidamente e costantemente tra modalità di trasmissione e di ricezione per non perdere il sincronismo.

<margin>
[picture:474:n_digital_voice_tdma:TDMA con tre connessioni su una frequenza]
</margin>

<tip>
La maggior parte degli amplificatori di potenza esterni non può commutare tra trasmissione e ricezione così rapidamente come sarebbe necessario per il TDMA. Pertanto, per DMR e altri metodi che utilizzano slot temporali, devono essere utilizzati esclusivamente amplificatori di potenza adatti a questo scopo. Altrimenti, la frequenza risulta occupata non solo durante il proprio slot temporale. Ciò può interferire con le trasmissioni di altre stazioni sulla stessa frequenza.
</tip>

[question:NE403]

---

A differenza delle trasmissioni analogiche, per le quali di solito è necessario conoscere solo la frequenza e il tipo di modulazione per stabilire una connessione con un altro partecipante, per la voce digitale spesso devono essere considerate più impostazioni, ad esempio il gruppo vocale, la stanza o il riflettore per l'interconnessione delle stazioni relè, o lo slot temporale TDMA da utilizzare.

<indepth>
A seconda del metodo, possono esserci anche una serie di altre impostazioni, ad esempio in DMR il codice colore, che consente a più gruppi di utenti di condividere una frequenza senza ascoltarsi a vicenda. Tali parametri devono essere impostati correttamente sull'apparecchio prima di iniziare una connessione affinché questa possa essere stabilita.
</indepth>

[question:NE402]

Oltre alla radiotelefonia FM, sui dispositivi portatili VHF/UHF e sulle stazioni relè vengono spesso utilizzati anche i metodi digitali DMR, D-Star o C4FM.

[question:NE307]

% TODO: La tabella non è menzionata e non è completa...
%<webmargin>
%| l: Metodo | l: Identificativo proprio | l: Chiamata di gruppo | l: Chiamata diretta | X: Altro |
%| M17 | Nominativo | - | Nominativo | Channel Access Number (CAN), velocità di trasmissione (1600 o 3200 bit/s) |
%| FreeDV | - | - | - | Modalità (1600, 700C, 700D, 700E, 2020) |
%| DMR | DMR-ID | Talkgroup | DMR-ID | Codice colore (da 1 a 4, nel radioamatoriale di solito 1), Slot temporale (TS 1 o TS 2) |
%| C4FM | Nominativo | Riflettore | - | |
%| D-Star | Nominativo | ? | ? | |
%[table:n_digital_voice_verfahren:Metodi per Digital Voice e possibili impostazioni]
%</webmargin>

<latexonly>
\newpage
</latexonly>
