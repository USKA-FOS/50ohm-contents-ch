Une mesure de courant ou de tension doit influencer le circuit le moins possible, car le fonctionnement normal s’effectue généralement sans les appareils de mesure correspondants. Pour cela, les ampèremètres et voltmètres possèdent des *résistances internes* de valeurs différentes. La résistance interne indique dans quelle mesure le flux de courant est limité par l’appareil de mesure et correspond en principe à une résistance normale. La résistance interne est également exprimée en ohms.

<margin>
[picture:238:e_strom_spannung_messung:Mesure simultanée du courant et de la tension]
</margin>

---

Un ampèremètre est branché en série avec le composant à mesurer, par exemple une résistance. Le même courant traverse donc le composant et l’appareil de mesure. Pour que le flux de courant soit le moins possible influencé par l’appareil de mesure, l’ampèremètre possède une résistance interne *faible*.

En revanche, les voltmètres ont une résistance interne *élevée*. L’appareil de mesure est installé en parallèle dans le circuit. Il relie ainsi deux points différents du circuit. La tension affichée est alors une mesure de l’intensité de la séparation des charges entre ces deux points. Un flux de courant dans cette branche parallèle réduirait justement cette séparation des charges, ce qui est empêché par la résistance interne élevée.

<indepth>
Idéalement, un ampèremètre aurait une résistance de $\qty{0}{\ohm}$ et un voltmètre une résistance de $\qty{\infty}{\ohm}$. En pratique, cela n’est cependant pas réalisable. C’est précisément ce que nous aborderons plus en détail dans le chapitre [sec:strom_spannung_messung_3].
</indepth>

[question:EI101]
[question:EI102]
