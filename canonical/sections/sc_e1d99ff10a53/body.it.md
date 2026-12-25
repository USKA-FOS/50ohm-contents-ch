Idealmente, le correnti attraverso il conduttore interno ed esterno di un cavo coassiale sono esattamente uguali in grandezza e opposte in direzione. La loro somma è quindi zero e in questo caso si parla di un puro *segnale differenziale*. Proprio in questa condizione non si verificano correnti sulla calza.

Se invece la somma del segnale è diversa da zero, allora è presente un cosiddetto *segnale di modo comune*. La componente di modo comune di una corrente nel cavo coassiale scorre sempre sulla superficie esterna del conduttore esterno ed è quindi una corrente di calza con l'onda di calza associata attorno al cavo coassiale.

[question:AG425]

Abbiamo già imparato che un cavo coassiale avvolto attorno a un nucleo di ferrite è adatto alla soppressione delle correnti sulla calza. Questa è una forma della cosiddetta *induttanza di modo comune*.

Una bobina d’arresto è una bobina che dovrebbe bloccare le correnti ad alta frequenza. L'induttanza di modo comune è un tipo di bobina d’arresto in cui due avvolgimenti separati sono avvolti sullo stesso nucleo magnetico. In questo caso, l'induttanza di modo comune è collegata in modo tale che i segnali differenziali, cioè segnali in cui la corrente in un avvolgimento scorre esattamente in direzione opposta a quella nell'altro avvolgimento e per il resto ha la stessa grandezza, non inducono un campo magnetico nel nucleo. L'induttanza di modo comune lascia quindi passare liberamente i segnali differenziali. Le componenti di modo comune, invece, ad esempio correnti che scorrono solo sul conduttore esterno e quindi solo in un avvolgimento, vengono bloccate dall'induttanza.

[question:AG426]

<margin>
[picture:633:e_mantelwellen:Correnti sulla calza]
</margin>

---

Un'alternativa all'induttanza di modo comune è rappresentata da un trasformatore di isolamento RF. Poiché l'avvolgimento primario e quello secondario non sono collegati tra loro, una corrente che entra nel trasformatore di isolamento da un polo deve (almeno approssimativamente) uscire dall'altro polo con la stessa grandezza. Una componente di modo comune è quindi esclusa.

<indepth>
Poiché tra le spire della bobina di un trasformatore di isolamento si forma una capacità e la bobina sviluppa anche una capacità rispetto all'altra bobina, anche un trasformatore di isolamento non sopprime completamente la componente di modo comune di un segnale.
</indepth>

[question:AJ115]

Se un cavo coassiale è privo di segnali RF di modo comune, il conduttore esterno non presenta tensione ad alta frequenza rispetto alla terra. Ciò è dovuto al fatto che con un segnale differenziale, cioè correnti opposte nel conduttore interno ed esterno, si forma un campo elettrico esclusivamente tra il conduttore interno e quello esterno. Visto dall'esterno, gli effetti delle due correnti si annullano, poiché la loro somma è zero. La presenza di correnti sulla calza è quindi direttamente correlata alla presenza di tensioni RF sul conduttore esterno.

Proprio tali tensioni sul conduttore esterno si verificano, ad esempio, quando colleghiamo un'antenna simmetrica al cavo, poiché al punto di alimentazione ogni braccio del dipolo presenta una tensione rispetto alla terra. Se colleghiamo i bracci rispettivamente a un conduttore del cavo coassiale, anche il conduttore esterno presenterà una tensione rispetto alla terra.

Le antenne ben messe a terra, invece, ad esempio un'antenna Groundplane con molte radiali ben accordate o interrate, presentano al punto di alimentazione delle radiali una tensione quasi zero rispetto alla terra. Le antenne Groundplane mal messe a terra, invece, possono essere suscettibili alle correnti sulla calza.

Un'altra possibilità per la formazione di correnti sulla calza è l'accoppiamento induttivo senza contatto nella calza coassiale. Ad esempio, se si fa passare un cavo di alimentazione parallelo a un braccio del dipolo, si verifica un accoppiamento attraverso il campo elettromagnetico vicino dell'antenna.

[question:AG427]

Per antenne completamente simmetriche, può essere utilizzato un cosiddetto balun di tensione per simmetrizzare le correnti nel cavo coassiale. Una struttura popolare è un autotrasformatore, in cui il cavo coassiale è collegato al centro e alla fine di una bobina e l'antenna è collegata alle due estremità della bobina.

<margin>
[picture:447:a_mantelwellen_spannungsbalun:Struttura di un balun di tensione]
</margin>

Con questa struttura, oltre alla simmetrizzazione desiderata, si verifica anche un raddoppio della tensione ($r = 2$) e una corrispondente riduzione della corrente alla metà, che corrisponde a una trasformazione di impedenza 1:4, cioè a un cavo coassiale da $\qty{50}{\ohm}$ deve essere collegata un'antenna con una resistenza di alimentazione preferibilmente di $\qty{200}{\ohm}$.

[question:AG421]
[question:AG422]

Questa struttura, tuttavia, è adatta a sopprimere le correnti sulla calza solo se l'antenna collegata si comporta effettivamente in modo simmetrico e non viene caricata in modo asimmetrico a causa di influenze ambientali.

Tutti i componenti che servono a sopprimere le correnti sulla calza hanno in comune che può comunque verificarsi un accoppiamento «senza contatto» attraverso i campi elettromagnetici vicini delle antenne direttamente sulla calza coassiale, cioè dietro l'induttanza di modo comune. Qui può aiutare, ad esempio, un'ulteriore induttanza di modo comune aggiuntiva a una certa distanza dall'antenna.

[question:AG428]
[question:AG429]
