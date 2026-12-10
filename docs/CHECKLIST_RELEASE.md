# Checklist de release eHome EMS

À suivre **à chaque nouvelle version**, y compris lors de la préparation d’une installation locale.

- [ ] Mettre à jour le README et le changelog : version, nouveautés, limites, lien de téléchargement et guide d’installation. Si la version est locale, la distinguer explicitement de la dernière version publique.
- [ ] Remplacer les captures touchées par les modifications de l’interface : exécuter l’interface avec des données simulées, contrôler la lisibilité et éviter toute donnée privée.
- [ ] Vérifier les liens et images avec `python scripts/check_documentation.py`, faire les tests Python et navigateur adaptés, puis contrôler la cohérence du numéro de version et l’intégrité du paquet avec `python scripts/build_test_package.py`.
- [ ] Avant toute publication, vérifier que les notes de la release correspondent à la version et que le workflow ne reprend pas une description précédente. Après publication autorisée, vérifier le tag, l’archive et le lien du README sur GitHub.
