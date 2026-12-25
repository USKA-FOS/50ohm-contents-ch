--- style="font-size: 0.8em;"
## Mesure de fréquence sur les récepteurs

* La *fréquence de réception* ne peut généralement pas être mesurée directement, car il n’y a pas de point de mesure  
* Pour vérifier, un *oscillateur* précis ou un générateur de fréquence est connecté à la prise d’antenne  
* Comparaison de la fréquence du générateur avec l’affichage du récepteur  
* Les oscillateurs/OCXO synchronisés par GPS offrent une précision supérieure

<note>
Un générateur de fréquence connecté directement peut facilement endommager l’*entrée du récepteur*. En cas de doute, la mesure doit être commencée avec la *tension* la plus basse du générateur et un *atténuateur*.
</note>

---

[question:AI511]

---

[question:AI504]

---

## Mesure de fréquence sur les émetteurs

* La mesure de fréquence sur les *émetteurs* est plus simple  
* Un *fréquencemètre* est connecté via un *atténuateur* à la prise d’antenne  
* La mesure n’est utile qu’avec une *porteuse* non modulée

<note>
Les émetteurs SSB ne produisent aucun *signal* sans modulation. Pour mesurer leur *fréquence d’émission*, on peut injecter un signal audio de fréquence connue dans la prise microphone. En USB, la fréquence audio est soustraite de la valeur mesurée par le *fréquencemètre* à la sortie de l’*émetteur*, en LSB elle est ajoutée.
</note>

---

[question:AI502]

---

[question:AI501]

---

## Mesure avec l’oscilloscope

* La mesure de fréquence à l’aide d’un oscilloscope n’est qu’un expédient, car ces *appareils* ont rarement une base de *temps* aussi précise que les *fréquencemètres*.

---

[question:AI503]

--- style="font-size: 0.8em;"
## Temps de porte

* Les *fréquencemètres* simples fonctionnent souvent avec un *temps de porte*  
* L’*appareil* active l’*entrée* pendant un certain *temps*, compte les périodes et calcule la *fréquence* à partir de cela  
* Un *temps de porte* de $\qty{1}{\second}$ donne directement la *fréquence* en $\unit{\hertz}$  
* *Temps de porte* court : mise à jour rapide
* *Temps de porte* long : résolution de fréquence plus fine

---

[question:AI505]


