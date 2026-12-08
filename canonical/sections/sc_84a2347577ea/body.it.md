In molti ambiti della tecnica delle alte frequenze, i rapporti di potenza svolgono un ruolo importante, ad esempio nel guadagno di un'antenna o di un amplificatore, o nell'attenuazione di un cavo. Finora abbiamo conosciuto queste relazioni sotto forma di semplici fattori, per esempio: «L'antenna ha un guadagno di fattore $2$».

Questi rapporti possono assumere valori numerici molto grandi o molto piccoli. Ad esempio, un ricevitore per onde corte ha un fattore di guadagno totale di $\num{1000000000000}$, cioè un uno con dodici zeri. Con numeri del genere i calcoli diventano rapidamente poco chiari, e si finisce inevitabilmente per contare gli zeri.

In parole semplici, esiste però uno strumento matematico per questo «contare gli zeri»: i logaritmi. Con il loro aiuto è inoltre possibile trasformare moltiplicazioni in addizioni e divisioni in sottrazioni. Questo rende i calcoli con numeri grandi molto semplici.

---

Si è quindi diffusa la consuetudine di esprimere i rapporti di potenza su una scala logaritmica.
Il logaritmo è l'operazione inversa dell'elevamento a potenza. Nel radioamatoriale utilizziamo di solito il logaritmo decimale («logaritmi in base dieci») in base $10$:

---

$a =\log_{10} (b) \qquad \text{se} \qquad b=10^{a}$

Il logaritmo di $100$ è $\log_{10}(100)=2$, poiché $10^2 = 100$. In altre parole: il numero $100$ ha due zeri.

<attention>
Un valore in dB esprime un rapporto di potenza o di tensione.

- Un valore in dB positivo indica un guadagno, un'amplificazione.
  Esempi: amplificatore, antenna con direttività

- Un valore in dB negativo indica una perdita, un'attenuazione.
  Esempi: cavo coassiale, collegamento radio verso un satellite
</attention>

<warning>
Una calcolatrice tecnico-scientifica offre oltre al logaritmo decimale (indicato con $\lg$ o $\log$) anche il logaritmo naturale *$\ln$*, che ha come base il numero di Eulero *$e=\num{2,7182818}\dots$*. Non confonderli!
</warning>	

<margin>
| c:dB | c:≈ Rapporto di potenza |
| $0$ | $1$ |
| $1,5$ | $\sqrt{2} = 1,41$ |
| $2,15$ | $1,64$ |
| $3$ | $2$ |
| $5$ | $\sqrt{10} = 3,16$ |
| $6$ | $4$ |
| $10$ | $10$ |
| $20$ | $100$ |
[table:e_dezibel_leistungsverhältnisse:Importanti rapporti di potenza in $\unit{\dB}$]
</margin>

Dal logaritmo decimale deriva il *bel* ($\unit{\bel}$). Il nome onora l'insegnante americano per sordi e pioniere del telefono, *Alexander Graham Bell*. Nell'esempio precedente avremmo potuto anche scrivere:

$\log_{10}(b)=\qty{a}{\bel}$

Di solito si usa invece del bel il *decibel* (simbolo di unità $\unit{\dB}$), cioè la decima parte di un bel:

$10 \cdot \log_{10}(b) = \qty{a}{\dB}$

---

La raccolta di formule indica per la conversione di un rapporto di potenza la seguente formula:

$g = 10\cdot \log_{10}\left(\frac{P_2}{P_1}\right)\unit{\dB}$

Dove $P_1$ corrisponde alla potenza d'ingresso e $P_2$ alla potenza d'uscita. Supponiamo ora di avere un amplificatore che amplifica la potenza d'ingresso $P_1=\qty{50}{\watt}$ a $P_2=\qty{100}{\watt}$, cioè la raddoppia. Secondo la nostra formula si ottiene il seguente fattore di guadagno in $\unit{\dB}$:

$g = 10\cdot \log_{10}\left(\frac{\qty{100}{\watt}}{\qty{50}{\watt}}\right)\unit{\dB} = 10\cdot \log_{10}\left(2\right)\unit{\dB} = 10\cdot \qty{0.301}{\dB} \approx \qty{3}{\dB} $

Per HB3 è inizialmente sufficiente conoscere il valore in decibel per il rapporto di potenza $2$. La raccolta di formule contiene una tabella, rappresentata anche nella Tabella [ref:e_dezibel_leistungsverhältnisse]. Da essa si può leggere che un rapporto di potenza di $2$ corrisponde a un valore in decibel di $\qty{3}{\dB}$. Il calcolo dettagliato con valori in decibel sarà trattato solo nella sezione [sec:dezibel_2].

<tip>
Senza calcolatrice si possono stimare i valori in decibel che terminano con «$0$»: basta coprire l'ultimo zero, la cifra rimanente indica allora il numero di zeri del fattore di rapporto. Esempio: $\qty{30}{\dB} \rightarrow 3 \rightarrow 3~\text{zeri} \rightarrow \text{fattore di rapporto}~1000$!
</tip>

<indepth>
Alcuni altri valori in decibel si possono stimare anche senza calcolatrice con la tabella seguente:
  
| c:dB | l:Fattore | c:dB | l:Rapporto |
| -3 | 0.5 | +3 | 2 |
| -6 | 0.25 | +6 | 4 |
| -10 | 1/10 | +10 | 10 |
| -20 | 1/100 | +20 | 100 |
| -30 | 1/1000 | +30 | 1000 |
[table:n_db_leistungsangaben:Valori in decibel (di potenza) spesso utilizzati]
</indepth>

<tip>
Combinando i valori sopra indicati si possono stimare altri valori senza calcolatrice.
  
| c:Fattore | c:dB | l:Derivazione |
| ×8 | 9 | 3+3+3 |
| ×20 | 13 | 10+3 |
| ×1/8 | -9 | -3-3-3 |
| ×50 | 17 | 20-3 |
| ×3 | 5 | approssimativamente |
| ×1.25 | 1 | 10-9 |
| ×1.5 | 2 | approssimativamente |
[table:n_db_beispiele:Esempi di dB]
</tip>

[question:EA107]

Oltre all'unità $\unit{dB}$, nella pratica si incontrano spesso anche indicazioni come $\unit{\dBi}$, $\unit{\dBm}$, $\unit{\dBW}$ o $\unit{\dBu}$. Questi suffissi indicano a quale grandezza di riferimento si riferisce il rispettivo valore in decibel. In particolare per le antenne incontreremo le indicazioni $\unit{\dBi}$ e $\unit{\dBd}$ nel capitolo [sec:antennengewinn]. Le altre grandezze come $\unit{\dBm}$ e $\unit{\dBW}$ saranno necessarie solo nel capitolo [sec:dezibel_2].
