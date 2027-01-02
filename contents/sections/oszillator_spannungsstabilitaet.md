La fréquence d'un VFO dépend directement de sa tension de service (tension continue). Ceci est principalement dû au fait que le point de fonctionnement du transistor de l'oscillateur dépend de la tension de service.
Pour atteindre une stabilité de fréquence aussi élevée que possible d'un VFO face aux fluctuations de la tension de service, celle-ci doit être *stabilisée* autant que possible par des mesures de conception de circuit appropriées. La tension de service d'un VFO doit donc être indépendante des tensions de service des autres étages (stabilisée) et être aussi bien *filtrée et découplée* que possible. Ceci peut être réalisé, par exemple, par un régulateur de tension fixe (voir figure [ref:a_osc_stab]).

[question:AD612]
[question:AD608]
[question:AD607]

<margin>
[picture:200:a_osc_stab:Régulateur de tension fixe]
</margin>

---

Avec une mauvaise stabilisation de la tension de service, des émetteurs CW très simples peuvent présenter une perturbation de la hauteur tonale, appelée *chirp* : au début de chaque point ou trait, la hauteur tonale est d'abord légèrement plus haute ou plus basse, puis se rapproche de la hauteur tonale réelle. Le mot anglais « chirp » se traduit littéralement par « gazouillis ». Lorsque la hauteur tonale se rapproche par le haut, l'effet acoustique rappelle effectivement un gazouillis.

[question:AD609]

<margin>
Voici un exemple d'un tel signal de chirp :

[include:applet_chirp_1]

Un autre exemple, un QSO entre RA1OW et OM3YCY, où l'effet de chirp est clairement audible dans le second passage :

[include:applet_chirp_2]

</margin>