# eHome EMS 0.2.22 — Cumuls photovoltaïques le soir

- Conserve l’accès aux dernières énergies photovoltaïques valides de History/Recorder lorsque le capteur devient indisponible : production du jour et compteur cumulé par onduleur, total du jour et somme des compteurs cumulés.
- Affiche la date des dernières valeurs connues ; ces valeurs conservées peuvent être incomplètes.
- Si l’onduleur était déjà indisponible à minuit, recherche la dernière référence antérieure (fenêtre bornée à 36 h avant minuit) et indique explicitement une **estimation du jour**. Cette différence peut inclure une fin de production de la veille ; elle n’est pas présentée comme une mesure exacte depuis minuit.
- Un compteur du jour datant d’hier, une source sans historique ou sans référence exploitable ne deviennent jamais une production quotidienne positive ou un zéro inventé.
- Les puissances instantanées et les commandes automatiques ne sont pas alimentées par ces anciennes valeurs. Les calculs des autres usages restent séparés.

Mise à jour : installer **0.2.22** dans HACS, redémarrer Home Assistant Core puis recharger le panneau. Garder les associations existantes. Vérifier la période des compteurs (cumul total ou aujourd’hui selon leur nature) et que Recorder conserve les sources d’énergie des onduleurs. Sans données conservées, les cumuls ne peuvent pas être reconstruits.

Tests simulés : quatre onduleurs indisponibles le soir, totaux et cumuls individuels, référence à minuit disponible ou absente, relecture après actualisation, Wh/kWh, changement de journée et historique absent. Aucun équipement réel commandé.
