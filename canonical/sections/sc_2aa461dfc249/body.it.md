<margin>
[picture:542:n_digital_voice_repeaternetwork:Rete di relè per Digital Voice: Relè DB0FZ con connessione Internet, Hotspot DN9YI e relè DB0HOB con collegamento radio a DB0FZ]
</margin>

Anche la voce può essere trasmessa in digitale, ad esempio con i metodi di trasmissione DMR, D-Star, C4FM e M17. Ciò può avvenire, a seconda del metodo, con un computer o anche con un apparecchio radio adatto allo scopo. In questo modo è possibile comunicare tramite relè VHF o UHF interconnessi con radioamatori di tutto il mondo. Se due o più relè sono collegati in rete, le trasmissioni ricevute da uno dei relè possono essere inoltrate tramite una rete, ad esempio HAMNET o Internet, e ritrasmesse su altre stazioni collegate. Per ottenere l'accesso a una tale rete di relè, è anche possibile gestire a casa un cosiddetto hotspot. Un hotspot può essere gestito solo sotto supervisione, cioè deve essere spento quando non si è sul posto, a meno che non sia segnalato all'UFCOM come stazione telecomandata. In onde corte le connessioni vocali digitali vengono stabilite principalmente in modo diretto, ad esempio con FreeDV.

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

Nella trasmissione vocale digitale i segnali vocali vengono convertiti in un flusso di dati prima della trasmissione. Più flussi di dati di questo tipo possono anche essere trasmessi in sequenza periodica e rapidamente alternata. Questo si chiama TDMA (Time Division Multiple Access) o multiplazione a divisione di tempo. In questo modo due o più connessioni vocali utilizzano praticamente contemporaneamente la stessa frequenza. Per un apparecchio radio ciò significa che, con il tasto PTT premuto, deve passare continuamente e rapidamente dalla modalità trasmissione a quella ricezione, per non perdere il ritmo. 

<margin>
[picture:474:n_digital_voice_tdma:TDMA con tre connessioni su una frequenza]
</margin>

<tip>
La maggior parte degli amplificatori di potenza esterni non può passare dalla modalità trasmissione a quella ricezione così rapidamente come sarebbe necessario per il TDMA. Pertanto, per DMR e altri metodi che utilizzano slot temporali, possono essere utilizzati solo amplificatori di potenza adatti allo scopo. Altrimenti accade che la frequenza venga occupata non solo durante il proprio slot temporale. Ciò può disturbare le trasmissioni di altre stazioni sulla stessa frequenza.
</tip>

[question:NE403]

---

A differenza delle trasmissioni analogiche, per le quali di solito devono essere note solo la frequenza e il tipo di modulazione per stabilire una connessione con un altro partecipante, per la voce digitale spesso devono essere considerate più impostazioni, ad esempio il gruppo di conversazione, la stanza o il riflettore per l'interconnessione dei relè o lo slot temporale TDMA da utilizzare.

<indepth>
A seconda del metodo, può esserci anche una serie di altre impostazioni, ad esempio in DMR il codice colore, con cui più gruppi di utenti possono condividere una frequenza senza ascoltarsi a vicenda. Tali parametri devono essere impostati correttamente sull'apparecchio prima di iniziare una connessione affinché questa possa stabilirsi.
</indepth>

[question:NE402]

Oltre alla radiotelefonia FM, sui ricetrasmettitori portatili VHF/UHF e sui relè vengono spesso utilizzati anche i metodi digitali DMR, D-Star o C4FM.

[question:NE307]

% TODO: Auf die Tabelle wird nicht eingegangen und sie ist nicht komplett ... 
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
