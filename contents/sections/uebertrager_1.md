Perché esiste una rete a tensione alternata di $\qty{230}{\volt}$? La tensione alternata offre un vantaggio decisivo rispetto alla tensione continua: può essere convertita facilmente e con basse perdite in altri valori di tensione utilizzando trasformatori. Ciò consente un adattamento efficiente della tensione per la trasmissione e l'utilizzo.

Grazie all'induzione reciproca (controinduzione) tra le bobine, l'energia può essere trasferita tra due bobine con tensione alternata, come mostrato nella figura [ref:e_netztrafo]. Nasce un nuovo componente, il *trasformatore*, abbreviato *trafo*. È costituito da due bobine accoppiate magneticamente tramite un nucleo di ferro o ferrite. Per distinguere i lati, si parla del lato primario con il numero di spire $N_P$ e del lato secondario con il numero di spire $N_S$.

<margin>
[picture:1017:e_netztrafo:Schema circuitale trasformatore]
</margin>

<margin>
[photo:239:e_Trafo mit getrennten Wicklungen:Trafo con avvolgimenti visibilmente separati]
</margin>

Un trasformatore serve a convertire un'alta tensione alternata, ad esempio $\qty{230}{\volt}$, in una tensione alternata più bassa, ad esempio $\qty{13,8}{\volt}$. Un trasformatore può trasmettere solo tensioni alternate. Se si applica erroneamente una tensione continua a un trasformatore, questo, a causa della bassa resistenza ohmica dell'avvolgimento primario, si comporta come un cortocircuito. Il trasformatore può surriscaldarsi fortemente e, nel peggiore dei casi, bruciarsi.

---

Il rapporto di trasformazione di un trasformatore può essere indicato come segue:

$r = \frac{N_P}{N_S} = \frac{U_P}{U_S}$

Il rapporto dei numeri di spire corrisponde quindi al rapporto delle tensioni. Riorganizzando questa equazione fondamentale, è possibile calcolare sia le tensioni $U$ che i numeri di spire $N$ sul lato primario o secondario.

<indepth>
Queste relazioni valgono per il caso ideale di un trasformatore a vuoto, cioè per il cosiddetto funzionamento a vuoto. Il funzionamento a vuoto significa che sul lato secondario non è collegato alcun carico.
</indepth>

[question:EC401]

Calcoliamo:

$\begin{align*}r = \frac{15}{1} = 15 &= \frac{\qty{230}{\volt}}{U_S} &\quad\quad\quad &|~\cdot~U_S\\[1.5ex]15 \cdot U_S &= \qty{230}{\volt} &\quad\quad\quad &|~:~15\\[1.5ex]U_S &= \frac{\qty{230}{\volt}}{15} = \qty{15,33}{\volt}\end{align*}$

[question:EC402]

Innanzitutto notiamo che $N_P = 5\cdot N_S$ e che è data $U_P = \qty{230}{\volt}$. Cerchiamo di nuovo la tensione $U_S$.

$r = \frac{5\cdot N_S}{N_S} = \frac{\qty{230}{\volt}}{U_S}$

Le $N_S$ si semplificano, quindi rimane solo:

$r = 5 = \frac{\qty{230}{\volt}}{U_S}$

Moltiplichiamo entrambi i lati per $U_S$ e dividiamo entrambi i lati per 5.

$U_S = \frac{\qty{230}{\volt}}{5} = \qty{46}{\volt}$

Nella domanda seguente è richiesto il numero di spire secondarie.

[question:EC403]

Sono dati $N_P=600$, $U_P=\qty{230}{\volt}$ e $U_S=\qty{11,5}{\volt}$. Si cerca il numero di spire secondarie $N_S$.

$\frac{600}{N_S} = \frac{\qty{230}{\volt}}{\qty{11,5}{\volt}}$

Questo si semplifica in:

$\frac{600}{N_S} = 20$

Moltiplichiamo entrambi i lati per $N_S$ e dividiamo entrambi i lati per $20$.

$N_S = \frac{600}{20} = 30$

Il seguente trasformatore aumenta la tensione d’uscita $U_S$, quindi il numero di spire secondarie deve essere maggiore del numero di spire primarie.

[question:EC404]

Sono dati $N_P= 150$, $U_P=\qty{45}{\volt}$ e $U_S=\qty{180}{\volt}$. Si cerca $N_S$.

Sostituiamo:

$ \frac{150}{N_S} = \frac{\qty{45}{\volt}}{\qty{180}{\volt}}$

Questo si semplifica in

$ \frac{150}{N_S} =0,25 $

Moltiplichiamo di nuovo entrambi i lati per $N_S$ e dividiamo entrambi i lati per $0,25$.

$ N_S= \frac{150}{0,25} = 600$