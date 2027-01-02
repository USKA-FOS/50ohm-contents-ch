Gli apparecchi radio a volte devono essere risintonizzati, ad esempio dopo riparazioni o quando i componenti sono cambiati a causa dell'invecchiamento. Per i ricevitori, la risintonizzazione include il controllo delle frequenze dell'oscillatore. Per questo si utilizza solitamente un frequenzimetro.

[question:EI501]

La figura [ref:e_frequenzzaehler1] mostra il display di un frequenzimetro. Il tre in apice a destra rappresenta, come su alcune calcolatrici, $\num{10^3}$. Il frequenzimetro misura quindi la frequenza $\qty{455}\cdot \qty{10^3}{\hertz}$ o $\qty{455}{\kilo\hertz}$. I dispositivi di misura più recenti mostrano direttamente il prefisso dell'unità invece della potenza di dieci.

<margin>
[photo:187:e_frequenzzaehler1:Display di un frequenzimetro che mostra $\qty{455}\cdot \qty{10^3}{\hertz}$]
</margin>

% Io (DL9MJ) l'ho rimosso per motivi di spazio
%<margin> 
%[photo:189:e_frequenzzaehler2:Multimetro che mostra $\qty{455}{\kilo\hertz}$ nella modalità di misura della frequenza. Sopra appaiono un simbolo per la bassa %tensione della batteria, l'umidità dell'aria e la temperatura. Questi valori non hanno nulla a che fare con la misura della frequenza.]
%</margin>

<indepth>
La frequenza $\qty{455}{\kilo\hertz}$ si presenta spesso come frequenza intermedia nei ricevitori a supereterodina e può essere misurata quando il ricevitore è sintonizzato su un segnale forte.
</indepth>

---

Nelle istruzioni di risintonizzazione spesso si richiede di impostare una frequenza con una precisione specifica, ad esempio $\pm\qty{10}{\hertz}$. In questi casi è utile tenere presente il valore posizionale delle singole cifre. La potenza di dieci indicata dallo strumento di misura, cioè nel caso di $\qty{455}{\kilo\hertz}$ il valore $\num{10^3}$ o $\num{1000}$, si riferisce sempre alla cifra direttamente prima della virgola. La cifra alla sua sinistra rappresenta quindi $\qty{10}{\kilo\hertz}$ o $\qty{10^4}{\hertz}$ e la cifra ancora più a sinistra, nell'esempio il quattro, rappresenta $\qty{100}{\kilo\hertz}$ o $\qty{10^5}{\hertz}$. Andando verso destra si procede nella direzione opposta.

 Nella figura [ref:e_frequenzzaehler_stellen] vediamo un esempio con una frequenza più alta.
  
<margin>
[picture:793:e_frequenzzaehler_stellen:Questo display rappresenta una frequenza in $\unit{\mega\hertz}$. Questo è anche il valore posizionale della cifra prima della virgola.]
</margin>

<attention>
Gli ingressi dei frequenzimetri possono avere un'alta resistenza interna. Lo conosciamo dai voltmetri e dagli oscilloscopi. Esistono però anche connettori con $\qty{50}{\ohm}$. Di solito sono particolarmente sensibili e il valore massimo di tensione o potenza specificato nel manuale d'uso del frequenzimetro non deve assolutamente essere superato.
</attention>

[question:EI502]
[question:EI503]

I frequenzimetri sono costruiti per un determinato intervallo di valori, ad esempio da $\qty{100}{\kilo\hertz}$ a $\qty{2}{\giga\hertz}$. Al di fuori di questo intervallo misurano in modo impreciso o per niente. Per misurare frequenze più alte esistono i divisori di frequenza. Essi dividono la frequenza di un segnale applicato al loro ingresso per un valore fisso e forniscono il risultato come oscillazione elettrica all'uscita. Vengono anche chiamati predivisori perché vengono collegati tra l'oggetto di misura e il frequenzimetro.

<margin>
[picture:10108:e_frequenzteiler:Divisore di frequenza tra l'oggetto di misura e il frequenzimetro]
</margin>

Spesso i predivisori dividono la frequenza per dieci. Se si applica $\qty{2,4}{\giga\hertz}$ all'ingresso di un tale divisore 10:1, il frequenzimetro collegato dopo mostrerà $\qty{240}{\mega\hertz}$ (vedi figura [ref:e_frequenzteiler]).

[question:EI504]
