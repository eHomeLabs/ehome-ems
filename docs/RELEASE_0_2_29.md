# eHome EMS 0.2.29

**Version locale, non publiée sur GitHub/HACS.** Pour installer la version publique, voir les [releases GitHub](https://github.com/eHomeLabs/ehome-ems/releases/latest). Les captures de cette page utilisent **des données simulées**.

## Courbes et fiches d’équipement

Les courbes de consommation sont harmonisées et adoucies sans dépasser les minimums et maximums mesurés. Les interruptions de mesure restent visibles. Les cartes Usages et Stockage sont alignées ; les micro-onduleurs disposent d’une illustration et d’un voyant d’état.

![Usages : cartes du cumulus et de la borne alignées](screenshots/v0.2.29/usages.webp)

![Stockage : cartes et courbes de batterie alignées](screenshots/v0.2.29/stockage.webp)

## Prévision photovoltaïque

La vue Photovoltaïque exploite la prévision horaire déjà fournie par Forecast.Solar dans Home Assistant si une seule configuration est chargée et si Home Assistant renvoie une prévision horaire exploitable. Sinon, le graphique de prévision reste indisponible ; les mesures réelles restent distinctes. Elle distingue la production mesurée aujourd’hui, le reste estimé et le total estimé pour demain. La courbe de demain indique le pic horaire et le meilleur créneau consécutif de deux heures, si les données le permettent.

La prévision concerne le périmètre configuré dans Forecast.Solar, pas nécessairement toute la toiture. Elle estime la production, pas le surplus, et ne déclenche aucune commande.

## Bilan Aujourd’hui

Le résumé compare le coût estimé de l’énergie importée au scénario où la même consommation viendrait entièrement du réseau, au même tarif. Les montants excluent l’abonnement et la revente ; la différence n’est pas une économie solaire isolée. Le classement présente jusqu’aux cinq principaux relevés journaliers d’appareils suivis, sans doubler une même source connue ; ce classement n’est pas à additionner au bilan de la maison.

![Aujourd’hui : coût estimé et classement des appareils](screenshots/v0.2.29/aujourd-hui.webp)

## Recharge du véhicule électrique

La carte de flux distingue une recharge en cours, une absence de recharge confirmée par le suivi du jour et une couverture incomplète. Elle ne reporte pas l’énergie d’une ancienne recharge dans le bilan du jour et ne transforme pas un manque de données en zéro.
