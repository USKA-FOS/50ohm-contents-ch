Un Low Noise Block Converter (LNB) est souvent utilisé lors du traitement de fréquences élevées dans la gamme des $\unit{\giga\hertz}$ pour les communications radioamateur par satellite. La figure [ref:a_lnb] montre une implémentation possible d'une station QO-100. Ici, le signal, typiquement reçu avec une antenne parabolique, est directement amplifié avec un faible bruit dans le LNB et converti vers une fréquence nettement plus basse, afin d'éviter les fortes pertes de câble qui se produiraient à haute fréquence.

<margin>
[picture:1094:a_lnb:LNB (bleu) et Bias-T (rouge) dans un émetteur-récepteur QO-100]
</margin>

[question:AF230]

Un LNB est un composant actif qui nécessite une alimentation électrique. Celle-ci est généralement fournie directement via le câble coaxial qui conduit au LNB. Pour cela, un soi-disant Bias-T est inséré dans le câble coaxial au niveau du point de réception. Sa tâche est l'alimentation en courant continu du LNB ainsi que la séparation de la tension continue du signal RF dans la suite de la chaîne de signal vers le récepteur.
Un LNB peut recevoir des signaux polarisés horizontalement ou verticalement. La commutation entre les deux directions de polarisation s'effectue ici via la valeur de la tension de service avec laquelle le LNB est alimenté. Les valeurs courantes sont par exemple $\qty{12}{\volt}$ et $\qty{18}{\volt}$.

[question:AF231]