Identifiant : ANO-01
Titre : une moyenne de 12 reçoit la mention « Passable »
Module / fonction : gestnotes/notes.py, mention()
Règle non respectée : R3 (de 12 à moins de 14 : « Assez bien »)
Test qui révèle le défaut : test_mention_aux_valeurs_limites[12-Assez bien]
Données d'entrée : moyenne = 12
Résultat attendu : « Assez bien »
Résultat obtenu : « Passable »
Sévérité : majeure (mention fausse sur le bulletin, mais le calcul de la moyenne n'est pas touché et une correction manuelle reste possible)
Priorité proposée : haute (à corriger avant la mise en production)