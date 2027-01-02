Un Low Noise Block Converter (LNB) viene spesso utilizzato nell'elaborazione di alte frequenze nella banda dei $\unit{\giga\hertz}$ nelle comunicazioni radioamatoriali via satellite. La figura [ref:a_lnb] mostra una possibile implementazione di una stazione QO-100. Qui il segnale, tipicamente ricevuto con un'antenna parabolica, viene amplificato a basso rumore direttamente nell'LNB e convertito a una frequenza significativamente più bassa, per evitare elevate perdite del cavo che si verificherebbero alle alte frequenze.

<margin>
[picture:1094:a_lnb:LNB (blu) e Bias-T (rosso) in un trasmettitore-ricevitore QO-100]
</margin>

[question:AF230]

Un LNB è un componente attivo, che necessita di un'alimentazione elettrica. Questa avviene solitamente direttamente tramite il cavo coassiale che porta all'LNB. A questo scopo, nella stazione ricevente viene inserito nel cavo coassiale un cosiddetto Bias-T. Il suo compito è l'alimentazione in corrente continua dell'LNB e la separazione della tensione continua dal segnale RF nel percorso successivo verso il ricevitore.
Un LNB può ricevere segnali polarizzati orizzontalmente o verticalmente. La commutazione tra le due direzioni di polarizzazione avviene tramite il valore della tensione di servizio con cui viene alimentato l'LNB. Valori tipici sono ad esempio $\qty{12}{\volt}$ e $\qty{18}{\volt}$.

[question:AF231]