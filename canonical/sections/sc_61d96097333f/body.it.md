Abbiamo già conosciuto antenne multibanda che sono intenzionalmente risonanti su più bande, ad esempio l'antenna alimentata all'estremità con trasformatore 1:49. Torniamo al nostro esempio della sezione [sec:strom_spannung_speisung_2]: un dipolo a semionda alimentato al centro può essere risonante, oltre che sulla sua frequenza fondamentale, anche sui multipli dispari di questa frequenza. Ad esempio, un dipolo progettato per la banda degli $\qty{80}{\meter}$ con una frequenza fondamentale di $\qty{3,5}{\mega\hertz}$ ha ulteriori risonanze approssimativamente a $\qty{10,5}{\mega\hertz}$ e $\qty{17,5}{\mega\hertz}$.

Per i multipli pari della frequenza fondamentale, ad esempio a $\qty{7}{\mega\hertz}$ o $\qty{14}{\mega\hertz}$, nel punto di alimentazione centrale si trova invece un minimo di corrente e quindi un'alta impedenza. Queste frequenze non sono quindi facilmente utilizzabili con un semplice dipolo alimentato al centro. Una possibilità per creare intenzionalmente risonanze aggiuntive su tali frequenze è il cosiddetto *dipolo a circuito trappola*, chiamato anche *dipolo a trappola*.

In un dipolo a circuito trappola, in ciascuna metà del dipolo si trova almeno un circuito oscillante parallelo costituito da una bobina e un condensatore. Tale circuito oscillante è chiamato *trappola* (dall'inglese «trap», trappola). Un circuito oscillante parallelo è ad alta impedenza alla sua frequenza di risonanza (cfr. figura [ref:a_sperrkreis]). Agisce quindi come *circuito trappola* e impedisce in gran parte che la corrente fluisca nella parte più esterna del dipolo. In questo modo, lo stesso dipolo può avere lunghezze elettriche diverse su diverse bande di frequenza.

<margin>
[picture:1036:a_sperrkreis:Risposta in frequenza qualitativa di un circuito oscillante parallelo (circuito trappola)]
</margin>

[question:AG109]
[question:AG110]

---

L'effetto di una trappola sul dipolo dipende da come la frequenza operativa si relaziona alla sua frequenza di risonanza $f_\mathrm{res}$.

* Per $f=f_\mathrm{res}$ il circuito oscillante parallelo è ad alta impedenza e agisce come circuito trappola. La parte esterna del dipolo viene così in gran parte separata dalla parte interna.
* Per $f<f_\mathrm{res}$ prevale l'effetto induttivo della trappola. Agisce in modo simile a una bobina di prolungamento e allunga elettricamente il radiatore.
* Per $f>f_\mathrm{res}$ prevale l'effetto capacitivo della trappola. Di conseguenza, il radiatore viene elettricamente accorciato.

<margin>
In questo applet si può studiare l'effetto di una trappola su un dipolo per diverse frequenze:

[include:applet_traps]
</margin>

Particolarmente chiaro è inizialmente il caso di risonanza. Se il dipolo è operato alla frequenza di risonanza della trappola (ad esempio $\qty{7.05}{\mega\hertz}$ nella nostra figura), il circuito oscillante parallelo è ad alta impedenza. Di conseguenza, scorre poca corrente nella parte esterna del dipolo. Il dipolo si comporta approssimativamente come se terminasse nella posizione della trappola.

[question:AG112]

Questa relazione può essere utilizzata per progettare un dipolo a due bande. Per la banda a frequenza più alta, la distanza tra le due trappole determina essenzialmente la lunghezza efficace del dipolo. A questa frequenza, i tratti di filo esterni vengono in gran parte disaccoppiati dall'effetto di blocco delle trappole, come se non ci fossero, e il dipolo si comporta come un dipolo più corto.

[question:AG116]

---

Se invece il dipolo è operato con una frequenza *inferiore* alla frequenza di risonanza della trappola (ad esempio $\qty{3.5}{\mega\hertz}$ nella nostra figura), il circuito oscillante non è più ad alta impedenza. Prevale il suo effetto induttivo. La trappola agisce quindi in modo simile a una bobina di prolungamento e allunga elettricamente il dipolo. In questo modo, l'intero dipolo, inclusi i tratti di filo esterni, può essere utilizzato per una banda di frequenza più bassa.

[question:AG111]

---

Per una frequenza *superiore* alla frequenza di risonanza, prevale invece l'effetto capacitivo della trappola. La trappola agisce quindi accorciando elettricamente il dipolo e può persino essere risonante, ad esempio, a $\qty{14}{\mega\hertz}$. Anche questo effetto dovrebbe essere considerato nella progettazione di un dipolo a circuito trappola.

[question:AG113]

---

Utilizzando più coppie di trappole, è possibile realizzare dipoli per ancora più bande di frequenza. In questo caso, le trappole per le frequenze più alte si trovano più all'interno, perché qui è necessaria la lunghezza efficace del dipolo più corta.

La trappola più interna viene quindi sintonizzata sulla frequenza prevista più alta. La successiva coppia di trappole, situata più all'esterno, viene sintonizzata sulla frequenza immediatamente inferiore e così via. Più bassa è la frequenza operativa, più grandi sono le parti del dipolo che diventano efficaci.

[question:AG115]
[question:AG114]

Le trappole non sono utilizzate solo nelle antenne a dipolo. Anche nelle antenne direttive come le antenne Yagi, i circuiti trappola possono essere utilizzati nei singoli elementi per rendere l'antenna utilizzabile su più bande di frequenza.
