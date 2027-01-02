I condensatori vengono utilizzati in molte applicazioni in serie, in parallelo o anche con tecniche di collegamento miste. Il collegamento in parallelo è più semplice da comprendere, quindi lo esaminiamo per primo.

Con il collegamento in parallelo, più piastre si trovano una di fronte all'altra e quindi la superficie delle piastre aumenta proporzionalmente. Di conseguenza, aumenta anche la capacità nel circuito totale.

<margin>
[picture:822:e_3C-parallel: Collegamento in parallelo di 3 condensatori]
</margin>

---

Con un collegamento in parallelo di due condensatori di uguale dimensione, la capacità raddoppia, mentre la tenuta in tensione rimane la stessa. Naturalmente, è possibile calcolare la capacità totale. La formula si trova nella raccolta di formule:

$C_{\mathrm{ges}} = C_{1} + C_{2} + C_{3} + \dots$

<tip>
La capacità totale nel collegamento in parallelo è sempre maggiore della capacità individuale più grande.
</tip>

Nel seguente esercizio c'è un'ulteriore difficoltà da individuare, poiché i prefissi dei valori di capacità sono diversi. Prima è necessario convertire tutti i valori in un prefisso comune. I numeri non dovrebbero essere troppo grandi né troppo piccoli, quindi si consiglia di scegliere il prefisso nano ($\unit{\nano}$).

$\begin{split} \qty{0,1}{\micro\farad} &= \qty{100}{\nano\farad} \\ \qty{50000}{\pico\farad} &= \qty{50}{\nano\farad}\end{split}$

Ora basta solo sommare tutti i valori in $\unit{\nano\farad}$.

[question:ED117]

<margin>
[photo:262:a_Netzteil BEKO PA $7 \times \qty{10000}{\micro\farad}$ parallel: Collegamento in parallelo di $7 \times \qty{10000}{\micro\farad}$ in un alimentatore di stadio finale]
</margin>

Come test di comprensione, si può utilizzare il prossimo esercizio.

[question:ED118]


---

Con un collegamento in serie di condensatori, come mostrato nella figura [ref:e_3C-parallel], la tenuta in tensione aumenta, ma la capacità diminuisce. Naturalmente, è possibile calcolare nuovamente la capacità totale. Questa è molto simile al collegamento in parallelo delle resistenze:

$\frac{1}{C_{\mathrm{ges}}} = \frac{1}{C_{1}} + \frac{1}{C_{2}} + \frac{1}{C_{3}}$

<margin>
[picture:823:e_3C-parallel:Collegamento in serie di 3 condensatori]
</margin>

<tip>
La capacità totale nel collegamento in serie è sempre minore della capacità individuale più piccola.
</tip>

<tip>
Per risolvere gli esercizi, si consiglia il seguente procedimento:
  
1. Disegna uno schema del circuito.
2. Scrivi i valori di capacità accanto ai componenti.
3. Converti in prefissi uguali.
4. Semplifica il circuito raggruppando parti di circuito dello stesso tipo.
5. Calcola passo dopo passo la capacità totale.
</tip>

Se tutti i condensatori hanno gli stessi valori di capacità, allora la capacità totale può essere facilmente calcolata dividendo una capacità individuale per 3. Nel seguente esercizio si calcola $\qty{0,33}{\micro\farad} / 3 = \qty{0,11}{\micro\farad}$.

[question:ED119]

Nel collegamento in serie di condensatori nel seguente esercizio, si trovano $\unit{\micro\farad}$ e $\unit{\nano\farad}$ come prefissi. È molto utile convertire prima $\qty{200000}{\nano\farad}$ in $\qty{200}{\micro\farad}$. Per un collegamento in serie, ora si può applicare la formula dalla raccolta di formule.


$C_{\mathrm{ges}} =\frac{1}{\frac{1}{\qty{100}{\micro\farad}} + \frac{1}{\qty{200}{\micro\farad}} + \frac{1}{\qty{200}{\micro\farad}}}$

[question:ED120]

---
  
Nella prossima domanda, 3 condensatori sono combinati in collegamento in serie e in parallelo.

[question:ED121]

Quale parte del circuito può essere semplificata per prima? Esatto: il collegamento in serie.
Questo sottogruppo ha come capacità totale la metà di $\qty{10}{\nano\farad}$, cioè $\qty{5}{\nano\farad}$. Ora è più semplice proseguire con il calcolo, poiché in un collegamento in parallelo i valori di capacità si sommano. Congratulazioni per il risultato di $\qty{10}{\nano\farad}$.

Gli esercizi successivi sono simili e facilmente risolvibili.

[question:ED122]
[question:ED123]
[question:ED124]

%<margin>
%
%Aiuti per la soluzione:
%
%*ED 118:* Collegamento in serie di $\qty{22}{\nano\farad}$, $\qty{0,033}{\micro\farad} = \qty{33}{\nano\farad}$ e $\qty{15000}{\pico\farad} = \qty{15}{\nano\farad}$.
%$\frac{1}{C_{\mathrm{ges}}} = \frac{1}{\qty{22}{\nano\farad}} + \frac{1}{\qty{33}{\nano\farad}} + \frac{1}{\qty{15}{\nano\farad}}$
%In realtà non è necessario calcolare, perché c'è solo un risultato minore di $\qty{15}{\nano\farad}$.
%*ED 120:* $\qty{50}{\micro\farad}$
%*ED 122:* $C_2 = \qty{1}{\micro\farad}$ e $C_3 = \qty{1}{\micro\farad}$ in collegamento in parallelo danno insieme $\qty{2}{\micro\farad}$. Con $C_1 = \qty{2}{\micro\farad}$ in serie si ottiene la metà, cioè $\qty{1}{\micro\farad}$.
%
%*ED 123:* $C_2 = \qty{4}{\nano\farad}$ e $C_3 = \qty{4}{\nano\farad}$ in collegamento in parallelo danno insieme $\qty{8}{\nano\farad}$. Con $C_1 = \qty{8}{\nano\farad}$ in serie si ottiene la metà, cioè $\qty{4}{\nano\farad}$.
%
%*ED 124:* $C_2 = \qty{100}{\nano\farad}$ e $C_3 = \qty{100000}{\pico\farad} = \qty{100}{\nano\farad}$ in collegamento in parallelo danno insieme $\qty{200}{\nano\farad}$. Con $C_1 = \qty{200}{\nano\farad}$ in serie si ottiene la metà, cioè $\qty{100}{\nano\farad}$.
%</margin>
