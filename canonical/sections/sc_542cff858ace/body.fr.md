Les valeurs limites d’immission de l'ORNI s'appliquent à toute installation de radioamateur fixe, indépendamment de la puissance. Le radioamateur doit prouver par le calcul qu'elles sont respectées (calcul des immissions de rayonnement non ionisant ou *déclaration d'émission*), par exemple pour une demande de permis de construire. Le calcul est basé sur la puissance rayonnée isotrope équivalente (PIRE), et non sur la seule puissance d'émission.

% Règle allemande supprimée : Déclaration à la BNetzA selon § 9 BEMFV à partir de 10 W PIRE ("autodéclaration")

Même sans calcul précis, il apparaît rapidement que la combinaison d'une puissance d'émission de $\qty{6}{\watt}$ et d'un gain d'antenne de $\qty{13}{\dBd}$ (facteur $\num{20}$) dans la question suivante donne une puissance rayonnée élevée.

<indepth>
Pour s'exercer, on peut tout de même faire le calcul : nous utilisons à nouveau la formule du recueil de formules : 

$P_\mathrm{ERP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a}{\qty{10}{\dB}}} = \qty{6}{\watt} \cdot 10^{\frac{\qty{13}{\dBd}}{\qty{10}{\dB}}} \approx \qty{120}{\watt}$

Ce calcul peut également être facilement effectué de tête, en décomposant le gain en parties significatives :
  
$\qty{13}{\dBd} = \qty{10}{\dB} + \qty{3}{\dB}$

On obtient ainsi :

$P_\mathrm{ERP} = \qty{6}{\watt} \cdot 10 \cdot 2 = \qty{120}{\watt}$
</indepth>

[question:EK104]

<law>
Le texte complet de la loi se trouve dans l'[Ordonnance sur la protection contre le rayonnement non ionisant, art. 13](https://www.fedlex.admin.ch/eli/cc/2000/38/de#art_13) 
</law>
  
La [directive pour la déclaration d'émission des installations de radioamateur](https://uska.ch/de/download/wegleitung-d-08-03-02-rev-a-1/) de l'USKA décrit comment déterminer la distance de sécurité. Les valeurs limites d’immission doivent être respectées partout où des personnes peuvent se trouver (ORNI art. 13).

<margin>
[Devenez membre de l'USKA maintenant !](https://uska.ch/de/uska-beitreten/)

L'*USKA* soutient ses membres pour la déclaration d'émission de leur propre station de radioamateur.
</margin>

% Source allemande supprimée : [Guide pour la réalisation de la déclaration des installations de radioamateur fixes selon §9 de la BEMFV](https://50ohm.de/abemfv)

Il est important de noter : la distance de sécurité ne se réfère pas à un point unique de l'antenne, mais à l'ensemble de la structure de l'antenne. Autrement dit, pour chaque point de l'antenne, il doit être assuré qu'en dehors de la distance de sécurité calculée, les valeurs limites sont respectées.

[question:EK107]
