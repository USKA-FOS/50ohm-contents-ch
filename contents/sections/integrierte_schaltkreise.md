I circuiti integrati sono circuiti complessi realizzati su un substrato semiconduttore. Rappresentano quindi un notevole vantaggio per la realizzazione di circuiti elettronici.

[question:AC601]

<margin>
[photo:334:a_ic:Trasmettitore in onde corte TinyWhisper della JKU Linz e JMU Würzburg realizzato come circuito integrato in tecnologia CMOS a 130 nm]
</margin>

Come classe speciale di circuiti integrati esistono i Monolithic Microwave Integrated Circuits (MMIC). Essi combinano sia componenti attivi che passivi sullo stesso substrato. Sono tipicamente progettati per un'impedenza di ingresso e di uscita di $\qty{50}{\ohm}$. Con essi è possibile ottenere un elevato guadagno in banda larga con pochi componenti.

[question:AC602]
[question:AC603]
[question:AC604]

---

Per risolvere i problemi dell'esame, è utile esaminare prima più attentamente il circuito della figura [ref:a_mmic].

I condensatori $C_1$ e $C_3$ fungono da condensatori di accoppiamento. Lasciano passare i segnali in alta frequenza, ma bloccano la tensione continua. Ciò impedisce che tensioni continue vengano trasmesse tra i vari stadi del circuito e influenzino il punto di funzionamento.

La bobina d’arresto nella linea di alimentazione $U_\mathrm{CC}$ impedisce che i segnali in alta frequenza possano fuoriuscire attraverso l'alimentazione elettrica. Per l'alta frequenza, la bobina d’arresto presenta un'elevata resistenza e agisce quindi come blocco. Il condensatore $C_2$ serve a disaccoppiare in alta frequenza la tensione di alimentazione. Conduce le componenti residue in alta frequenza verso massa e assicura che la tensione di alimentazione rimanga stabile dal punto di vista dell'alta frequenza. Insieme alla bobina d’arresto forma un disaccoppiamento in alta frequenza della tensione di servizio. Questo circuito lo impareremo più avanti come «Bias-T».

Una particolarità di molti MMIC è che la tensione di alimentazione viene fornita attraverso l'uscita. La resistenza $R_\text{BIAS}$ imposta il punto di funzionamento del MMIC.

<margin>
[picture:773:a_mmic:Circuito MMIC]
</margin>

A seconda del problema, dalla caduta di tensione sul MMIC si può prima determinare la caduta di tensione sulla resistenza $R_\text{BIAS}$. Con il valore di resistenza noto, si può poi calcolare la corrente attraverso il circuito. La stessa corrente scorre anche attraverso il MMIC, permettendo ad esempio di determinare la potenza dissipata termica.

I problemi seguenti possono quindi essere risolti in modo molto simile ai circuiti già noti con transistor bipolari.

[question:AF425]
[question:AF426]
[question:AF427]

% Un notevole vantaggio nella realizzazione di circuiti elettronici
% è l'uso di circuiti integrati.
% Un circuito integrato contiene in un contenitore un circuito elettronico complesso,
% realizzato su un chip.

% "Informazione aggiuntiva" Applicazioni pratiche:
% Amplificatori operazionali: vedi sezione ...
% Amplificatori in bassa frequenza: vedi sezione ...
% Amplificatori a microonde MMIC: vedi sezione ...
% Circuito combinato mixer e oscillatore: vedi sezione ...
% Ricevitori completi: vedi sezione ...
% Circuiti digitali: vedi sezione ...
% Circuiti PLL: vedi sezione ...

% Con pochi componenti esterni è possibile realizzare, ad esempio, un amplificatore audio, un oscillatore con mixer o addirittura un completo
% ricevitore in onde corte.
% Immagine di un IC con designazione del tipo e schema a blocchi, ad es. LM386
% Per frequenze da circa 100 MHz vengono utilizzati i cosiddetti Monolithic Microwave Integrated Circuit (MMIC).
% Immagine MMIC MSA 0686 o ERA 3
% Si tratta di un amplificatore che può amplificare in banda larga la banda di frequenza da 100 MHz a 2 GHz di circa 20dB
% ed è adattato al carico di 50 ohm sia in ingresso che in uscita.
% È sufficiente impostare la corrente per il punto di funzionamento secondo il datasheet, affinché il MMIC non venga
% sovraccaricato termicamente.
% Per una data tensione di servizio, è necessario calcolare una resistenza e il suo carico elettrico.

% Poiché il MMIC ha un contenitore per la tecnologia SMD, è necessario realizzare anche il circuito esterno in tecnologia SMD.
% La struttura complessiva dell'amplificatore sarà quindi significativamente più piccola rispetto alla precedente tecnologia a circuiti discreti.
% Immagine Confronto tra circuito discreto e MMIC



