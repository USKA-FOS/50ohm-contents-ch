Si une installation de radioamateur fixe émet avec une puissance rayonnée effective supérieure à $\qty{6}{\watt}$ ERP, le radioamateur doit prouver par calcul que les valeurs limites d’immission de l’ORNI sont respectées (calcul des immissions de rayonnement non ionisant ou *déclaration d’émission*). La valeur déterminante est $\qty{6}{\watt}$ ERP – et non $\qty{6}{\watt}$ de puissance d'émission !

% Règle allemande supprimée : Déclaration à la BNetzA selon § 9 BEMFV à partir de 10 W EIRP ("Selbsterklärung")

Même sans calcul précis, il apparaît rapidement que la combinaison de $\qty{6}{\watt}$ de puissance d'émission et d’un gain d'antenne de $\qty{13}{\dBd}$ (facteur $\num{20}$) dans la question suivante dépasse nettement la valeur limite de $\qty{6}{\watt}$ ERP.

<indepth>
Pour s’exercer, on peut tout de même faire le calcul : nous utilisons à nouveau la formule du recueil de formules : 

$P_\mathrm{ERP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a}{\qty{10}{\dB}}} = \qty{6}{\watt} \cdot 10^{\frac{\qty{13}{\dBd}}{\qty{10}{\dB}}} \approx \qty{120}{\watt}$

Ce calcul peut aussi être facilement effectué de tête, en décomposant le gain en parties significatives individuelles :
  
$\qty{13}{\dBd} = \qty{10}{\dB} + \qty{3}{\dB}$

On obtient ainsi :

$P_\mathrm{ERP} = \qty{6}{\watt} \cdot 10 \cdot 2 = \qty{120}{\watt}$
</indepth>

[question:EK104]

<law>
On trouve le texte complet de la loi dans l’[Ordonnance sur la protection contre le rayonnement non ionisant, art. 13](https://www.fedlex.admin.ch/eli/cc/2000/38/de#art_13) 
</law>
  
La [Directive pour la déclaration d’émission des installations de radioamateur](https://uska.ch/de/download/wegleitung-d-08-03-02-rev-a-1/) de l’USKA décrit comment la distance de sécurité est déterminée. Les valeurs limites d’immission doivent être respectées partout où des personnes peuvent se trouver (ORNI art. 13).

<margin>
L’*USKA* soutient ses membres pour la déclaration d’émission de leur propre station de radioamateur.

[Devenir membre de l’USKA maintenant !](https://uska.ch/de/uska-beitreten/)
</margin>

% Source allemande supprimée : [Guide pour la déclaration des installations de radioamateur fixes selon §9 de la BEMFV](https://50ohm.de/abemfv)

Il est important de noter : la distance de sécurité ne se réfère pas à un point unique de l’antenne, mais à l’ensemble de la structure de l’antenne. Autrement dit, pour chaque point de l’antenne, il faut s’assurer qu’en dehors de la distance de sécurité calculée, les valeurs limites sont respectées.

[question:EK107]
