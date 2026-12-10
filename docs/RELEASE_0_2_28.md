# eHome EMS 0.2.28

**Version locale, non publiée sur GitHub/HACS.** Pour installer la version publique, voir les [releases GitHub](https://github.com/eHomeLabs/ehome-ems/releases/latest). Les captures ci-dessous montrent l’interface 0.2.28 avec des **données simulées**.

## Courbes et couleur par équipement

Les mini-graphiques de Vue d’ensemble, Mes Appareils, Stockage, Photovoltaïque et Usages reprennent le style du tableau de bord EMS. Les couleurs distinguent les sources et les catégories d’appareils. Les courbes de puissance montrent les six dernières heures conservées par Home Assistant Recorder, et celles des compteurs journaliers dans Aujourd’hui montrent leur évolution depuis minuit. Une absence de données n’est pas assimilée à zéro. L’onglet Historique redondant est retiré du panneau EMS ; les données et le détail Home Assistant restent accessibles depuis les valeurs.

![Vue d’ensemble : courbes par source d’énergie](screenshots/v0.2.28/vue-ensemble.webp)

![Mes Appareils : couleurs par catégorie](screenshots/v0.2.28/mes-appareils.webp)

![Aujourd’hui : évolution des compteurs depuis minuit](screenshots/v0.2.28/aujourd-hui.webp)

## Flux jour et nuit

Le fond suit la hauteur et l’azimut du soleil dans Home Assistant, ou l’heure locale si l’entité Soleil est indisponible. Le seuil d’animation à 10 W reste purement visuel.

| Jour | Crépuscule |
| --- | --- |
| ![Carte de flux en journée](screenshots/v0.2.28/flux-jour.webp) | ![Carte de flux au crépuscule](screenshots/v0.2.28/flux-crepuscule.webp) |

## Stockage et usages

Les illustrations des batteries, du cumulus et de la borne électrique sont remplacées. Une borne au repos affiche « Pas de charge en cours ». Jusqu’à 48 recharges enregistrées par borne sont regroupées par mois et année, avec le coût estimé de chaque recharge lorsqu’il peut être calculé. La dernière recharge conservée par une ancienne version est reprise si elle est exploitable ; les autres ne sont pas reconstituées.

![Stockage : nouvelles illustrations et courbes de charge et décharge](screenshots/v0.2.28/stockage.webp)

## Alertes et Notifications

Les règles et le journal ont deux espaces distincts. Les conditions, capteurs, destinataires et statuts sont plus faciles à repérer. Actualiser le journal ne réinitialise pas les réglages en cours de saisie.

![Alertes : règles et journal dans deux panneaux](screenshots/v0.2.28/alertes.webp)
