Per calcolare la distanza di sicurezza da un'antenna, esiste una formula approssimativa. La troviamo nella raccolta di formule: 

$ E = \frac{\sqrt{\qty{30}{\ohm}\cdot P_\text{EIRP}}}{d} $

Questa può essere rapidamente risolta per la distanza di sicurezza $d$: 

$ d = \frac{\sqrt{\qty{30}{\ohm}\cdot P_\text{EIRP}}}{E} $

La raccolta di formule ha anche un'annotazione, che la formula sopra è valida solo al di fuori del campo vicino reattivo, cioè nel campo vicino radiativo e nel campo lontano, a partire da $ d > \frac{\lambda}{2\pi} $.

Ciò è dovuto al fatto che solo nel campo lontano il campo elettrico e quello magnetico hanno una relazione di fase fissa e costante tra loro. Nel campo vicino reattivo attorno a un'antenna, invece, possono verificarsi localmente forti sovraelevazioni sia del campo elettrico che di quello magnetico. Questi effetti non possono essere rilevati in modo affidabile con le formule approssimate per il campo lontano. Per i calcoli nel campo vicino reattivo, cioè per distanze $d \le \frac{\lambda}{2\pi}$, sono quindi generalmente necessarie simulazioni numeriche, ad esempio con [EZNEC](https://www.eznec.com/) o [Grasp/TICRA Student-Edition](https://www.ticra.com/software/ticra-tools-student-edition/). Questi programmi di simulazione possono calcolare anche il campo lontano. L'uso di simulatori numerici non è rilevante per l'esame; può però acquisire importanza in pratica per la valutazione delle antenne. La formula approssimata fornisce risultati utili anche nel campo vicino radiativo, con alcune limitazioni (non per antenne magnetiche, non per antenne molto corte).

<indepth>
Il campo lontano di una sorgente di radiazione è la regione in cui i vettori dell'intensità del campo elettrico ($E$) e dell'intensità del campo magnetico ($H$) sono perpendicolari tra loro e non presentano differenze di fase. 

Il confine tra campo lontano e campo vicino dipende principalmente dalla lunghezza d’onda.

Il campo vicino si suddivide in campo vicino *reattivo* e campo vicino *radiativo*. È pratico che nel campo vicino radiativo si possa comunque utilizzare la formula per il campo lontano. Ciò perché la formula approssimata fornisce qui stime molto conservative, cioè le intensità di campo effettive sono inferiori a quelle calcolate. Si è dalla parte della sicurezza. 
  
Con la formula $ d > \frac{\lambda}{2\pi} $ ci assicuriamo quindi di essere al di fuori del *campo vicino reattivo*.

L'USKA supporta i suoi membri nella preparazione di una dichiarazione di emissione concreta per la propria antenna radioamatoriale:
Come procedere è descritto nella [Guida alla dichiarazione di emissione per antenne radioamatoriali](https://uska.ch/de/download/wegleitung-d-08-03-02-rev-a-1/).
Come viene calcolata l'intensità di campo è mostrato nel [calcolo delle immissioni dell'USKA](https://uska.ch/de/download/immissionsberechnung-d-08-02-03-rev-a/).
Per il calcolo stesso, nell'area membri sotto [Calcolo delle emissioni](https://uska.ch/de/mitglieder/antennen/emissions-berechnung/) sono disponibili programmi e fogli Excel (solo per membri USKA).

[Diventa ora membro dell'USKA!](https://uska.ch/de/uska-beitreten/)

% Fonte tedesca rimossa: [Spiegazioni sulla BEMFV](https://50ohm.de/ebemfv)
</indepth>

%TODO-DARC Applet creare: https://www.leifiphysik.de/elektrizitaetslehre/elektromagnetische-wellen/versuche/dipolstrahlung-animation 

A questo fatto si riferisce la seguente domanda:

[question:EK105]

Per $\qty{3,5}{\mega\hertz}$ il campo vicino radiativo inizia solo a $\qty{13,64}{\meter}$.

$\begin{split} d &> \frac{\lambda}{2 \cdot \pi}\\ d &> \frac{\qty{85,7}{\meter}}{2 \cdot \pi}\\ d &> \qty{13,64}{\meter}\end{split}$
 
La distanza determinata di $\qty{3,65}{\meter}$ si trova chiaramente nel campo vicino reattivo ed è quindi non valida. Invece della formula approssimata per il campo lontano, deve essere scelto un altro metodo. Possibili opzioni sono misurazioni delle componenti di campo E e H, simulazioni o calcoli del campo vicino.

Affinché la seguente domanda possa essere risposta, deve essere calcolato dove inizia il campo vicino radiativo per la banda dei $\qty{160}{\meter}$ e degli $\qty{80}{\meter}$.

[question:EK106]

Per $\qty{160}{\meter}$ vale: $d > \frac{\qty{160}{\meter}}{2\pi} = \qty{25,5}{\meter}$
 
Per $\qty{80}{\meter}$ vale: $d > \frac{\qty{80}{\meter}}{2\pi} = \qty{12,7}{\meter}$

Il calcolo non è valido se la distanza per $\qty{160}{\meter}$ è inferiore a $\qty{25,5}{\meter}$ e per $\qty{80}{\meter}$ inferiore a $\qty{12,7}{\meter}$.

%%%%

Nella seguente domanda deve ora essere calcolata per la prima volta una corretta distanza di sicurezza. 

[question:EK108]

Innanzitutto dobbiamo calcolare la potenza irradiata in $P_\textrm{EIRP}$. Inoltre notiamo che il guadagno d'antenna è indicato in $\unit{\dBd}$. Per questo utilizziamo nuovamente la formula della raccolta di formule:

$P_\text{EIRP} = P_\text{Sender} \cdot 10^{\frac{g_d-a+\qty{2,15}{\dB}}{\qty{10}{\dB}}} = \qty{100}{\watt} \cdot 10^{\frac{\qty{7,5}{\dBd}-\qty{1,5}{\dB}+\qty{2,15}{\dB}}{\qty{10}{\dB}}} \approx \qty{653}{\watt}$

La somma dei guadagni e delle attenuazioni dell'intero sistema d'antenna è il guadagno d'antenna di $\qty{7,5}{\dBd}$, meno l'attenuazione del cavo di $\qty{1,5}{\dB}$ e più il guadagno di $\qty{2,15}{\dBi}$ per il radiatore isotropo (il guadagno d'antenna si riferisce al dipolo).

In alternativa, come già nelle sezioni precedenti, possiamo determinare i rispettivi fattori per i guadagni e l'attenuazione.
$\qty{7,5}{\dB} - \qty{1,5}{\dB} = \qty{6}{\dB}$, che corrisponde a un fattore di $\num{4}$. Il fattore per $\qty{2,15}{\dBi}$ è $\num{1,64}$.

$P_\textrm{EIRP} = \qty{100}{\watt} \cdot 4 \cdot 1,64 = \qty{656}{\watt}$

---

I risultati dei due metodi di calcolo dovrebbero essere uguali. Tuttavia differiscono leggermente. Ciò è il risultato di arrotondamenti nei due fattori. La potenza calcolata arrotondata è comunque sufficientemente precisa per risolvere correttamente la domanda. Inseriamo quindi questo valore nella formula della distanza:

$ d = \frac{\sqrt{\qty{30}{\ohm}\cdot P_\text{EIRP}}}{E} = \frac{\sqrt{\qty{30}{\ohm}\cdot \qty{656}{\watt}}}{\qty{28}{\volt\per\meter}} \approx \qty{5}{\meter}  $

La distanza di sicurezza di $\qty{5}{\meter}$ è stata determinata con la formula per il campo lontano. Pertanto è valida solo se si trova al di fuori del campo vicino reattivo. Questo può essere rapidamente verificato come sopra.

$\begin{split} d &> \frac{\lambda}{2\pi}\\ d &> \frac{\qty{10}{\meter}}{2\pi}\\ d &> \qty{1,6}{\meter} \end{split}$

La distanza di sicurezza calcolata di $\qty{5}{\meter}$ è maggiore di $\qty{1,6}{\meter}$ e si trova al di fuori del campo vicino reattivo. Il calcolo è quindi valido. La risposta corretta è $\qty{5}{\meter}$.

<indepth>
Nella tabella nella sezione [sec:dezibel_1] per $\qty{6}{\dB}$ è indicato un fattore di $\num{4}$. Questo è un valore arrotondato ed è in realtà $\num{3,981071706}$. Ecco perché si verifica l'errore di arrotondamento.
</indepth>

<tip>
La dichiarazione di emissione non deve essere presentata; deve però essere disponibile su richiesta, ad esempio su richiesta dell'autorità o in caso di domanda di costruzione di un'antenna.
</tip>
