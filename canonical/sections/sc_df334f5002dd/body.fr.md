Les composants SMD ne mesurent que quelques millimètres. SMD signifie Surface-Mounted Device (en français : composant monté en surface). Contrairement aux composants classiques, ils n'ont pas de connexions filaires mais sont soudés directement sur le circuit imprimé – sans aucun trou pour les fils de connexion. Dans ce qui suit, nous nous intéressons au marquage des résistances SMD.

<margin>
[photo:318:e_platine_smd:Circuit imprimé avec composants SMD]
</margin>

---

La figure [ref:e_smd] montre une résistance SMD. Pour indiquer sa valeur, des chiffres y sont imprimés – dans ce cas, les chiffres 113. La valeur de la résistance est alors obtenue comme suit : tous les chiffres sauf le *dernier* sont pris comme valeur numérique pure. Dans l'exemple 113, on obtient donc *11* comme valeur numérique. Le *dernier* chiffre indique la *puissance de dix* par laquelle les autres chiffres doivent être multipliés. Un 1 représente la première puissance de dix $10^1$, un 2 la deuxième puissance de dix $10^2$, etc.

<margin>
[picture:1006:e_smd:Composant SMD]
</margin>

Dans notre exemple, nous obtenons donc : $11 \cdot 10^3$, soit $\qty{11000}{\ohm}$ ou $\qty{11}{\kilo\ohm}$.

[question:EC114]
[question:EC115]
[question:EC116]
[question:EC117]