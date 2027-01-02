Come già mostrato nella sezione [sec:gleichrichter_1], un singolo diodo lascia passare solo la semionda positiva. Per ottenere da ciò una tensione continua utilizzabile, è necessario almeno un condensatore aggiuntivo che livelli la tensione d’uscita pulsante (vedi circuito [ref:a_einweggleichrichtung_c]).

<margin>
[picture:795:a_einweggleichrichtung_c:Raddrizzatore a semionda con condensatore]
</margin>

---

Durante la semionda positiva, il diodo $D$ conduce e lascia fluire la corrente. In questo periodo, il condensatore $C_L$ si carica al valore di picco della tensione alternata. Al momento della semionda negativa, il diodo $D$ blocca la corrente e il condensatore $C_L$ si scarica attraverso la resistenza di carico $R_L$.

Pertanto, sulla resistenza di carico $R_L$ si stabilisce una tensione continua leggermente pulsante $U_L$ (cfr. fig.[ref:a_Restwelligkeit]). Più grande è la capacità del condensatore, più uniforme sarà la tensione continua livellata sulla resistenza di carico.

<margin>
[picture:75:a_Restwelligkeit:Ondulazione della tensione continua d’uscita $U_L$]
</margin>

Tuttavia, nel dimensionamento del diodo e del condensatore, dobbiamo sapere che le tensioni del trasformatore sono indicate come tensioni efficaci $U_{\mathrm{eff}}$. Pertanto, dobbiamo prima determinare la tensione di picco $\hat{U}$.

$\hat{U} = \sqrt{2} \cdot U_{\mathrm{eff}}$

Se su un trasformatore è indicata, ad esempio, la tensione $U_a = \qty{15}{\volt}$, calcoliamo:

$\hat{U} = \sqrt{2} \cdot U_{\mathrm{eff}} = \sqrt{2} \cdot \qty{15}{\volt} = \qty{21,21}{\volt}$

Pertanto, senza carico, si stabilirà una tensione di picco a vuoto di circa $\qty{21}{\volt}$.

[question:AD302]

Nella domanda seguente, dobbiamo applicare il rapporto di trasformazione del trasformatore per determinare la nostra tensione d’uscita. Quindi, per la tensione efficace d’ingresso $U_{\mathrm{eff}}$ inseriamo un ventesimo della tensione d’ingresso del trasformatore di $\qty{230}{\volt}$. Dalla tensione di picco possiamo poi aggiungere ancora metà della tensione per considerare il margine di sicurezza.

[question:AD303]

Per risolvere il seguente esercizio, dobbiamo riconoscere che il valore di picco della semionda negativa e la tensione del condensatore si sommano e caricano il diodo in polarizzazione inversa. Questa è la tensione più alta che può verificarsi sul diodo in polarizzazione inversa.

Calcoliamo: $U_{\mathrm{sperr}} = 2 \cdot \hat{u}$
Da considerare sono poi il rapporto di trasformazione $5 : 1$ del trasformatore di rete e il margine di sicurezza del $\qty{20}{\percent}$.

[question:AD304]

<indepth>
%ARK:tinyurl-Link (https://tinyurl.com/22m65xlw) risolto, per accedere direttamente - senza pubblicità e ritardi - alla simulazione falstad.
%ARK:Il parametro running=true provoca un avvio immediato della simulazione.
%ARK:Il parametro ctz designa il circuito simulato.

Con la seguente [simulazione di un raddrizzatore a semionda](https://www.falstad.com/circuit/circuitjs.html?ctz=CQAgjCAMB0l3BWcMBMcUHYMGZIA4UA2ATmIxAUgoqoQFMBaMMAKADcQU89OFDPuIACzYUUcDRCikVWdAQsAKgJ4o+wvFRFitUaGIYwhxSpCGRCfQnjD5s4aBjAjLkYmpTZsJYo3IxSYhYAEw0qNX5CFCFefjFgugAzAEMAVwAbABcWAGMQKJiI-OjhUXEYeHso6CFjUS4iShRibz04VgB3MNKxAp6oFgAnEBw49VH+qls4Fi6+oomiyFnimO0R1vXlgAcQTXD1ff77WRWJ9aOts9aio6WWXaFNWO71k4HdsAwx-i-+N-KKz+Ly4qnUyy6wPWoMmD26YHcq3AiPeEKRCN6JXuXSeU0RuJeywA9uBejEtNgEDFCOY9BApiwScx8uTSlTwIQ5BBuYzwEgaeIROywJy6ZxwLyeAKKeznjAIPZWEA&running=true) si può osservare chiaramente il comportamento del raddrizzatore a semionda del circuito [ref:a_einweggleichrichtung_c]. Anche l’ondulazione residua, come mostrata nella figura [ref:a_Restwelligkeit], può essere osservata.
</indepth>
