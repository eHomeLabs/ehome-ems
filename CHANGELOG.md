# Changelog

## 0.2.25

- Corrige l’énergie quotidienne des compteurs de session réinitialisables, notamment la recharge VE.
- Additionne les variations positives Recorder de la journée même lorsque le compteur de session est revenu à zéro après la recharge.
- Conserve le calcul existant pour les compteurs cumulés et les compteurs journaliers.


## 0.2.23

- Ouvre directement la fiche native Home Assistant sur les puissances et énergies cliquées.

- Remplace le critère météo par un seuil d’énergie mesurée pour le complément HC de journée.
- Démarre immédiatement sous le seuil et vise l’objectif total, avec décision persistée.
- Privilégie les statistiques Recorder pour distinguer l’énergie quotidienne du cumul des appareils et calculer leur coût.

Détails : [release 0.2.23](docs/RELEASE_0_2_23.md).

## 0.2.22

- Récupère les dernières énergies photovoltaïques valides dans History/Recorder lorsque les onduleurs sont indisponibles, sans en déduire une puissance nulle.
- Affiche les cumuls de compteurs par onduleur et au global, séparément de la production du jour.
- Signale les valeurs conservées avec leur date ; si la référence à minuit est indisponible, le calcul depuis la dernière référence de veille est explicitement une estimation.
- Ne reporte pas la production journalière d’hier sur aujourd’hui. Les valeurs manquantes restent indisponibles.

Détails : [release 0.2.22](docs/RELEASE_0_2_22.md).

## 0.2.21

- Limite le volet fermé « Mesures du routeur » au forçage, maximum d’eau, puissance cumulus et surplus envoyé ; les deux mesures spécifiques utilisent des sources dédiées, sans assimiler le complément réseau au solaire.

- Regroupe les réglages et le suivi de chauffe dans la fiche cumulus/routeur de la page Usages ; retire l’onglet Stratégie et la simulation de priorités de l’interface. Les objectifs enregistrés et leurs identifiants sont conservés.
- Renomme les horaires de complément en « Complément HC de nuit ».

- Permet les modifications ciblées malgré les sources déjà manquantes sur un autre appareil, sans modifier ses associations. Les sources de la fiche modifiée et les nouvelles erreurs restent contrôlées.
- Les erreurs du formulaire indiquent le nom de l’équipement, le champ et l’entité concernés.

## 0.2.20

- Lit directement les compteurs journaliers, sans dépendance à History.
- Utilise un état cumulatif inchangé depuis avant minuit comme référence valide pour 0 kWh aujourd’hui.
- Affiche le coût quotidien de la borne dans la vue d’ensemble, distinct des sessions.

Détails : [release 0.2.20](docs/RELEASE_0_2_20.md).

## 0.2.19

- Supprime le blocage ECS basé sur l’âge des rapports du compteur cumulatif.
- Conserve la dernière valeur connue pour information en cas d’indisponibilité, sans l’utiliser pour commander.
- Maintient les suspensions sur source invalide, compteur en baisse et historique absent.
- Retire le réglage d’ancienneté de l’éditeur ECS ; conserve les réglages existants.

Détails et mise à jour : [release 0.2.19](docs/RELEASE_0_2_19.md).

## 0.2.18

- Consolide les développements ECS/F1ATB et sessions VE existants, réutilise la PR #22 pour les prévisions horaires.
- Ajoute jauges jaunes configurables, synthèse et voyants de disponibilité HA aux appareils.
- Ajoute réserve batterie 30 % / seuil minimal 10 % et budget au-dessus du seuil le plus élevé, sans commande batterie ni basculement électrique.
- Filtre les sources metering par métadonnées HA, groupe par appareil et permet d'élargir la liste compatible.
- Affiche le tableau météo horaire, conserve les historiques et associations.
- Supprime la publication concurrente ; génère archives et empreintes de la bonne version après tests complets.
- Exécute tous les tests Python et JavaScript dans les workflows de livraison.

Détails, limites et mise à jour : [release 0.2.18](docs/RELEASE_0_2_18.md).
