# eHome EMS 0.2.21 — Chauffe du cumulus dans Usages

- Les réglages, le suivi de cycle, les heures creuses et les commandes de chauffe sont regroupés dans **Usages → fiche du cumulus → Stratégie de chauffe du cumulus**. Les identifiants, paramètres et autorisations des objectifs existants sont conservés.
- L’onglet Stratégie et la simulation de priorités sont retirés de l’interface. L’ancien onglet mémorisé redirige vers Usages.
- Les horaires du complément principal portent le libellé **Complément HC de nuit**. Pour un contrat 01:00–07:00, renseigner ces heures ; le créneau météo HC reste distinct. La mise à jour ne change pas les heures déjà enregistrées.
- Sur une fiche F1ATB HTTP, **Mesures du routeur**, fermé par défaut, ne montre que **Forçage**, **Température max de l’eau**, **Puissance du cumulus**, **Surplus envoyé**. L’ouverture et les mesures globales non attribuées au cumulus ne sont plus affichées dans cette fiche.
- Dans **Modifier le routeur**, associer les sources dédiées du maximum de température (capteur ou input_number) et du surplus solaire envoyé (W/kW ou Wh/kWh). Sans source dédiée, la mesure reste indisponible : la consommation totale du cumulus comprend les compléments réseau ; ni celle-ci ni l’injection réseau ne sont transformées en surplus solaire envoyé.
- Une entité déjà manquante sur un autre appareil ne bloque plus une modification ciblée. Les associations de la fiche modifiée, les nouvelles erreurs et les doublons restent contrôlés. Les erreurs indiquent le nom de l’équipement, le champ et l’entité.

## Mise à jour

Actualiser les informations du dépôt dans HACS, installer **0.2.21**, redémarrer **Home Assistant Core**, puis rouvrir le panneau (actualisation forcée du navigateur si nécessaire). Ne pas supprimer l’intégration ; les associations et objectifs sont conservés.

Pour activer un objectif, utiliser un compteur cumulatif du seul cumulus, confirmer explicitement sa nature et enregistrer le mode automatique. Les protections natives du cumulus et les contrôles du routeur restent actifs. Un objectif de 3 kWh suit l’énergie reçue sur le cycle 07:00 → 07:00, pas la température garantie de l’eau.

Validation sur données simulées : tests Python et JavaScript, navigateur desktop/mobile, associations dédiées, changement d’onglet, enregistrement et conservation des identifiants. La CI valide également les versions HA 2026.9.1 et 2026.11.0b0 et construit l’archive de release. Aucun équipement réel commandé pendant les tests.
