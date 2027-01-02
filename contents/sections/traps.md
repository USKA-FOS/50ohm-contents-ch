Le antenne multibanda che sono intenzionalmente risonanti su più bande le abbiamo già conosciute, ad esempio l'antenna alimentata all'estremità con trasformatore 1:49. Torniamo al nostro esempio della sezione [sec:strom_spannung_speisung_2]: un dipolo a semionda alimentato al centro può essere risonante, oltre che alla sua frequenza fondamentale, anche sui multipli dispari di questa frequenza. Ad esempio, un dipolo progettato per la banda dei $\qty{80}{\meter}$ con una frequenza fondamentale di $\qty{3,5}{\mega\hertz}$ ha ulteriori risonanze approssimativamente a $\qty{10,5}{\mega\hertz}$ e $\qty{17,5}{\mega\hertz}$.

Per i multipli pari della frequenza fondamentale, ad esempio a $\qty{7}{\mega\hertz}$ o $\qty{14}{\mega\hertz}$, si trova invece al punto di alimentazione centrale un minimo di corrente e quindi un'alta impedenza. Queste frequenze non sono quindi utilizzabili senza ulteriori accorgimenti in un semplice dipolo alimentato al centro. Una possibilità per creare intenzionalmente risonanze aggiuntive su tali frequenze è il cosiddetto *dipolo a circuito trappola*, chiamato anche *dipolo a trappola*.

In un dipolo a circuito trappola si trova in ciascuna metà del dipolo almeno un circuito oscillante parallelo costituito da una bobina e un condensatore. Un tale circuito oscillante viene chiamato *trappola* (dall'inglese «trap», trappola). Un circuito oscillante parallelo è ad alta impedenza alla sua frequenza di risonanza (cfr. figura [ref:a_sperrkreis]). Agisce allora come *circuito trappola* e impedisce in gran parte che la corrente fluisca nella parte più esterna del dipolo. In questo modo, lo stesso dipolo può avere lunghezze elettriche diverse su più bande di frequenza.

<margin>
[picture:1036:a_sperrkreis:Risposta in frequenza qualitativa di un circuito oscillante parallelo (circuito trappola)]
</margin>

[question:AG109]
[question:AG110]

---

L'effetto di una trappola sul dipolo dipende da come la frequenza operativa si colloca rispetto alla sua frequenza di risonanza $f_\mathrm{res}$.

* Per $f=f_\mathrm{res}$ il circuito oscillante parallelo è ad alta impedenza e agisce come circuito trappola. La parte esterna del dipolo viene così in gran parte separata dalla parte interna.
* Per $f<f_\mathrm{res}$ prevale l'effetto induttivo della trappola. Agisce in modo simile a una bobina di prolungamento e allunga elettricamente il radiatore.
* Per $f>f_\mathrm{res}$ prevale l'effetto capacitivo della trappola. Di conseguenza, il radiatore viene elettricamente accorciato.

<margin>
In questo applet si può esaminare l'effetto di una trappola su un dipolo per diverse frequenze:

[include:applet_traps]
</margin>

Particolarmente chiaro è inizialmente il caso di risonanza. Se il dipolo viene operato alla frequenza di risonanza della trappola (ad esempio $\qty{7,05}{\mega\hertz}$ nella nostra figura), il circuito oscillante parallelo è ad alta impedenza. Pertanto, scorre poca corrente nella parte esterna del dipolo. Il dipolo si comporta approssimativamente come se terminasse nella posizione della trappola.

[question:AG112]

Questa relazione può essere utilizzata per progettare un dipolo a due bande. Per la banda a frequenza più alta, la distanza tra le due trappole determina essenzialmente la lunghezza efficace del dipolo. A questa frequenza, i tratti di filo esterni vengono in gran parte isolati dall'effetto di blocco delle trappole, come se non ci fossero, e il dipolo si comporta come un dipolo più corto.

[question:AG116]

---

Se invece il dipolo viene operato con una frequenza *al di sotto* della frequenza di risonanza della trappola (ad esempio $\qty{3,5}{\mega\hertz}$ nella nostra figura), il circuito oscillante non è più ad alta impedenza. Prevale il suo effetto induttivo. La trappola agisce quindi in modo simile a una bobina di prolungamento e allunga elettricamente il dipolo. In questo modo, l'intero dipolo, compresi i tratti di filo esterni, può essere utilizzato per una banda di frequenza più bassa.

[question:AG111]

---

Per una frequenza *al di sopra* della frequenza di risonanza prevale invece l'effetto capacitivo della trappola. La trappola agisce quindi accorciando elettricamente e può persino essere risonante, ad esempio, a $\qty{14}{\mega\hertz}$. Anche questo effetto dovrebbe essere considerato nella progettazione di un dipolo a circuito trappola.

[question:AG113]

---

Con più coppie di trappole si possono realizzare dipoli per ancora più bande di frequenza. In questo caso, le trappole per le frequenze più alte si trovano più all'interno, perché qui è necessaria la lunghezza efficace del dipolo più corta.

La trappola più interna viene quindi sintonizzata sulla frequenza più alta prevista. La successiva coppia di trappole, situata più all'esterno, viene sintonizzata sulla frequenza immediatamente inferiore e così via. Più bassa è la frequenza operativa, maggiori sono le parti del dipolo che diventano efficaci.

[question:AG115]
[question:AG114]

Le trappole non sono utilizzate solo nelle antenne a dipolo. Anche nelle antenne direttive come le antenne Yagi, i circuiti trappola possono essere utilizzati nei singoli elementi per rendere l'antenna utilizzabile su più bande di frequenza.
