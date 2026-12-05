# eHome EMS 0.2.23 — Complément HC de journée et énergie quotidienne

## Eau chaude : l’énergie mesurée remplace la météo

Le complément HC de journée ne dépend plus des prévisions. Au premier relevé valide dans le créneau (12h30–14h30 par défaut), si l’énergie reçue sur le cycle est strictement sous 50 % de l’objectif, le complément démarre immédiatement et vise 100 % de l’objectif total. Il ne s’arrête pas au passage des 50 %. Arrêt à l’objectif ou à la fin du créneau, puis retour au routage automatique. Le complément HC de nuit conserve son calcul avant l’échéance (par exemple 7h).

Exemple simulé : objectif 3 kWh, reçu 0,37 kWh à 12h30 → complément de 2,63 kWh, soit environ 88 minutes à 1800 W. Si 1,5 kWh ou plus sont déjà reçus, aucun complément de journée n’est déclenché. Les apports solaires et réseau sont comptés une seule fois par le compteur du cumulus.

La décision du créneau est persistée pour résister au rechargement de l’intégration. Les anciens paramètres de créneau, d’activation et de fraction sont conservés : la fraction devient le seuil de déclenchement. Un complément auparavant activé avec météo adopte cette nouvelle règle après mise à jour ; les compléments désactivés le restent. Il n’y a plus d’entité météo à renseigner dans cet éditeur. En cas de redémarrage ou de mesure indisponible à l’ouverture du créneau, l’évaluation se fait au premier relevé valide pendant le créneau.

Baux courts, retour Auto, priorités manuelles, contrôle de disponibilité et détection de baisse du compteur restent actifs. Aucune valeur manquante n’est remplacée par zéro. En observation, aucune commande. Aucun changement de firmware du routeur n’est nécessaire pour ce pilotage HTTP existant.

## Appareils : différencier le quotidien du cumul

Pour les compteurs cumulés des appareils, l’affichage quotidien et le coût utilisent prioritairement les statistiques Recorder depuis minuit, avec ajout de la variation du compteur depuis le dernier intervalle terminé. Un cumul de 50,47 kWh avec 0,06 kWh consommé dans la journée doit afficher 0,06 kWh aujourd’hui ; le total ne doit pas servir de consommation ni de base au coût quotidien. Les statistiques sont converties en kWh, sans addition au résultat de History. Les références manquantes, trous et valeurs invalides ne produisent pas de zéro fictif. Sans statistiques exploitables, le calcul History existant est conservé.

## Statistiques natives Home Assistant

Un clic sur une puissance ou une énergie ouvre directement la fiche native Home Assistant de l’entité source (historique/statistiques selon les capacités de cette entité), sans graphique intermédiaire EMS. Le clavier Entrée/Espace est pris en charge. Pour un total de plusieurs sources sans entité propre, choisir d’abord la source à consulter.

## Mise à jour et validation

Actualiser les informations du dépôt dans HACS, installer **0.2.23**, redémarrer HA et rouvrir le panneau. Vérifier le créneau, le seuil de déclenchement et l’activation du complément HC de journée. Les associations existantes sont conservées.

Tests simulés : déclenchement à 12h30, franchissement des 50 %, arrêt à l’objectif/14h30, reprise après rechargement, priorité au mode observation, complément de nuit, compteur indisponible ; énergie et coût quotidiens d’une cafetière à compteur cumulatif, conversion Wh/kWh et intervalle en cours. Aucun équipement réel commandé pendant les tests.
