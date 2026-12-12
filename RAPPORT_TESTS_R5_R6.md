# Rapport de tests — R5 et R6

## 1. Objectif

Ce rapport présente les tests réalisés pour les règles suivantes :

- **R5** : règles de validation d'une unité d'enseignement (UE) ;
- **R6** : règles de validation d'un semestre.

Les tests ont été ajoutés uniquement dans le dossier `tests/`.

## 2. Outils utilisés

- Python et pytest
- Fichier principal des tests : `tests/test_ue.py`
- Fixtures communes : `tests/conftest.py`

## 3. Exécution des tests

Commande utilisée :

```bash
.venv/bin/python -m pytest tests/test_ue.py -v
```

Résultat global :

- **13 tests exécutés**
- **11 tests réussis**
- **2 tests échoués**

## 4. Tests de la règle R5

### 4.1 Validation d'une UE

Une UE est validée si :

- sa moyenne est supérieure ou égale à `10` ;
- aucune note d'EC n'est strictement inférieure à `5`.

Les valeurs limites suivantes ont été testées :

| Moyenne de l'UE | Note d'EC | Résultat attendu |
| --- | --- | --- |
| 10 | 5 | Validée |
| 10 | 4.99 | Refusée |
| 9.99 | 5 | Refusée |
| 9.99 | 4.99 | Refusée |

### 4.2 Contraintes complémentaires

Les tests ont également vérifié que :

- une UE doit contenir au moins un EC ;
- les crédits d'une UE doivent être strictement positifs ;
- les coefficients d'un EC doivent être strictement positifs ;
- une note strictement inférieure à `5` est éliminatoire ;
- une note égale à `5` n'est pas éliminatoire.

## 5. Tests de la règle R6

Les tests ont vérifié que :

- un semestre doit contenir au moins une UE ;
- la moyenne du semestre est calculée à partir des moyennes des UE pondérées par les crédits ;
- un semestre est validé si sa moyenne est supérieure ou égale à `10` et si aucune UE n'a une moyenne strictement inférieure à `8` ;
- les crédits obtenus correspondent aux crédits des UE validées, sauf lorsque le semestre est validé ;
- une UE sous `8` entraîne le refus du semestre ;
- un semestre dont la moyenne est insuffisante est refusé.

## 6. Anomalie détectée

Deux tests échouent actuellement :

- `test_table_decision_r5[10-5-True]`
- `test_note_egalement_a_5_n_est_pas_eliminatoire`

Les deux échecs concernent une note égale à `5`.

Selon la règle R5, une note égale à `5` **n'est pas éliminatoire** : une note éliminatoire est une note strictement inférieure à `5`.

Cependant, l’implémentation actuelle utilise une comparaison avec `<=` dans `gestnotes/ue.py` :

```python
ec.note <= NOTE_ELIMINATOIRE
```

Cette comparaison considère une note égale à `5` comme éliminatoire. La comparaison attendue est donc :

```python
ec.note < NOTE_ELIMINATOIRE
```

## 7. Conclusion

Les tests réalisés permettent de couvrir les principales conditions de R5 et R6 ainsi que leurs valeurs limites.

Sur les 13 tests exécutés :

- 11 tests passent ;
- 2 tests détectent une anomalie concernant la limite exacte de `5`.
