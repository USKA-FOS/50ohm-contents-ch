La *Sintesi Digitale Diretta*, in inglese *Direct Digital Synthesis* o abbreviato DDS [index:Direkte Digitale Synthese] [index:DDS], serve per la generazione di segnali periodici con una frequenza regolabile in modo molto fine. Oggi, oltre alla sintesi di frequenza con circuiti PLL, viene spesso utilizzata nei moderni apparati per radioamatori. Un vantaggio essenziale di una DDS consiste nel fatto che la frequenza di uscita può essere impostata digitalmente con una risoluzione molto elevata. Inoltre, è possibile cambiare molto rapidamente tra diverse frequenze, poiché non è necessario che un anello di controllo si agganci a una nuova frequenza, come avviene in una PLL classica.

<margin>
[picture:1082:a_dds_aufbau:Schema a blocchi di un DDS (Direct Digital Synthesizer)]
</margin>

La struttura fondamentale di una DDS è rappresentata nella figura [ref:a_dds_aufbau]. Un generatore di clock genera un segnale di clock con una frequenza fissa $f_\mathrm{Takt}$. Ad ogni impulso di clock, un accumulatore di fase [index:DDS:Phasenakkumulator], chiamato anche in modo semplificato contatore di indirizzi, incrementa il suo valore di fase corrente dell'incremento di fase $K$:

$\varphi_{n+1} = \varphi_n + K$

L'incremento di fase $K$ viene anche chiamato *Tuning Word*. Determina di quanti passi di fase l'accumulatore di fase viene avanzato ad ogni impulso di clock. Il valore corrente dell'accumulatore di fase serve come indirizzo per una tabella dei valori, chiamata anche *tabella di consultazione*. Per la generazione di un'oscillazione sinusoidale, questa tabella contiene i valori digitali di ampiezza di un periodo sinusoidale completo. Per ogni valore di fase viene letto il corrispondente valore di ampiezza dalla tabella sinusoidale. La dimensione dell'incremento di fase $K$ determina la velocità con cui viene percorsa la tabella sinusoidale e quindi la frequenza del segnale di uscita. L'incremento di fase può essere controllato, ad esempio, da un microcontrollore. Un registro acquisisce il valore digitale di ampiezza in sincronia con il segnale di clock e lo passa a un convertitore D/A. Questo converte la sequenza dei valori digitali di ampiezza in un segnale analogico, inizialmente a gradini. Un filtro passa-basso successivo rimuove le componenti di segnale ad alta frequenza indesiderate e smussa il segnale di uscita.

---

Un esempio rende questo chiaro: Con un incremento di fase di $K=1$, il valore di fase viene incrementato ad ogni impulso di clock di esattamente un passo ($\varphi_{n+1} = \varphi_n + 1$). La tabella sinusoidale viene così percorsa passo dopo passo. Quando viene generato un periodo completo, il contatore di indirizzi viene azzerato e l'accumulatore di fase ricomincia dall'inizio. Il segnale di uscita risultante è rappresentato nella figura [ref:a_dds_phaseninkrement_k1].

<margin>
[picture:1083:a_dds_phaseninkrement_k1:Segnale di uscita con incremento di fase $K=1$]
</margin>

---

Se l'incremento di fase viene raddoppiato a $K=2$, il valore di fase aumenta ad ogni impulso di clock di due passi ($\varphi_{n+1} = \varphi_n + 2$). Di conseguenza, viene chiamato solo ogni secondo valore di fase e la tabella sinusoidale viene percorsa due volte più velocemente. La durata del periodo del segnale di uscita si dimezza e la sua frequenza raddoppia. Questo è rappresentato nella figura [ref:a_dds_phaseninkrement_k2].

<margin>
[picture:1084:a_dds_phaseninkrement_k2:Incremento di fase doppio e frequenza di uscita doppia]
</margin>

[question:AD620]
[question:AD621]

<indepth>
Se l'accumulatore di fase ha una larghezza di $N$ bit, può rappresentare $2^N$ valori di fase diversi. Quando viene superato il valore massimo, il contatore va in overflow e ricomincia dall'inizio:

$\varphi_{n+1} = \left(\varphi_n + K\right) \bmod 2^N$

Questo overflow corrisponde al passaggio da $\qty{360}{\degree}$ di nuovo a $\qty{0}{\degree}$. L'incremento di fase $K$ può essere scelto quasi arbitrariamente e non deve essere una potenza di due. In questo modo è possibile generare anche frequenze di uscita che non sono divisori interi della frequenza di clock.

Una DDS inoltre non è limitata alle oscillazioni sinusoidali. Se la tabella dei valori contiene, ad esempio, i valori di ampiezza di un'onda triangolare o a dente di sega, la DDS può generare anche queste forme d'onda.

La qualità del segnale di uscita dipende principalmente dalla stabilità e dal jitter [index:Jitter] del generatore di clock, nonché dalla risoluzione e linearità del convertitore D/A. A causa del numero limitato di valori di fase e ampiezza, si generano errori di quantizzazione e componenti spettrali aggiuntive. Un filtro passa-basso successivo sopprime gran parte di queste componenti di segnale indesiderate.
</indepth>
