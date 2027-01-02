Una linea di alimentazione può essere rappresentata come un circuito di molte piccole induttanze e capacità, come mostrato nella figura [ref:a_wellenwiderstand]. Da questi cosiddetti valori di induttanza per unità di lunghezza $L'$ in $\unit{\henry\per\metro}$ e capacità per unità di lunghezza $C'$ in $\unit{\farad\per\metro}$ si ricava l'impedenza caratteristica $Z_0$ della linea. In generale vale:

$Z_0 = \sqrt{\frac{L'}{C'}}.$

<margin>
[picture:1108:a_wellenwiderstand:Impedenza caratteristica di una linea di alimentazione]

| X: Proprietà               | l: Valore                               |
| Impedenza                     | $\qty{50}{\ohm}$                      |
| Banda di frequenza              | $ < \qty{1}{\giga\hertz}$             |
| Capacità per unità di lunghezza              | $\qty{100}{\pico\farad\per\metro}$    |
| Induttanza per unità di lunghezza           | $\qty{0,25}{\micro\henry\per\metro}$  |
| Velocità di propagazione  | $\qty{66}{\percent}$                  |
[table:a_rg58:Dati tecnici da una scheda tecnica di un cavo coassiale RG-58]
</margin>

La tabella [ref:a_rg58] mostra i dati tecnici di un cavo coassiale RG-58. L'impedenza caratteristica è di $\qty{50}{\ohm}$, la capacità per unità di lunghezza $\qty{100}{\pico\farad\per\metro}$ e l'induttanza per unità di lunghezza $\qty{0,25}{\micro\henry\per\metro}$. Da questi valori si può calcolare l'impedenza caratteristica con la formula sopra:

$Z_0 = \sqrt{\frac{\qty{0,25}{\micro\henry\per\metro}}{\qty{100}{\pico\farad\per\metro}}} = \sqrt{\qty{2500}{\ohm\squared}} = \qty{50}{\ohm}$

Se questi valori di capacità e induttanza per unità di lunghezza non sono noti, esistono formule nella raccolta di formule che si basano sulle dimensioni geometriche della linea e sulla costante dielettrica relativa del materiale dielettrico/isolante.

L'impedenza caratteristica $Z_0$ di una linea bifilare simmetrica dipende, ad esempio, dalla distanza tra i conduttori ($a$) e dal loro diametro ($d$) nonché dalla costante dielettrica relativa $\epsilon_\mathrm{r}$ del materiale dielettrico/isolante interposto. L'equazione fornita nella raccolta di formule vale per $a/d > 2,5$:

$Z_0 = \dfrac{\qty{120}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{2\cdot a}{d}\right)}$

Qui $\ln$ è il logaritmo naturale.

[question:AG305]

L'impedenza caratteristica $Z_0$ di una linea coassiale dipende dal rapporto tra il diametro interno del conduttore esterno ($D$) e il diametro del conduttore interno ($d$) nonché dal materiale dielettrico/isolante interposto. Dalla raccolta di formule ricaviamo:

$Z_0 = \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}$

Qui $\ln$ è il logaritmo naturale e $\epsilon_\mathrm{r}$ è la costante dielettrica relativa del materiale dielettrico/isolante.

[question:AG306]
[question:AG307]

Quando una linea viene terminata con la sua impedenza caratteristica, cioè quando a un'estremità viene collegato un componente o un'antenna che presenta esattamente la stessa resistenza dell'impedenza caratteristica della linea, si parla di adattamento. In questo caso le onde non vengono riflesse a questa estremità del cavo.

[question:AG304]
