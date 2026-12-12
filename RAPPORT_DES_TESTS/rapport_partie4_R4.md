# Partie 4 : Règle R4 (matricule et nom d'un étudiant)

**Fichier testé :** `gestnotes/etudiant.py`, classe `Etudiant`
**Fichier de tests :** `tests/test_etudiant.py`

## 1. Règle testée

- Le matricule est « ETU » suivi d'**exactement 6 chiffres** (ex. `ETU123456`).
- Le nom ne peut être ni vide, ni composé uniquement d'espaces, et il est enregistré sans les espaces au début et à la fin.
- L'e-mail est facultatif (`None` si absent).
- Toute donnée invalide lève une `ValueError`.

## 2. Stratégie de test

Tests **paramétrés** (`pytest.mark.parametrize`) pour couvrir plusieurs valeurs avec un seul test. Les cas sont répartis en trois familles : cas valides, cas limites et types incorrects.

| Catégorie | Cas testés | Nb de tests |
|---|---|---|
| Cas valides | étudiant correct, e-mail absent (`None`), e-mail fourni, nom nettoyé de ses espaces | 4 |
| Matricule invalide | 5 chiffres, 7 chiffres, lettre parmi les chiffres, minuscules, mauvais préfixe, sans préfixe, vide, espace avant, espace après, retour à la ligne | 10 |
| Matricule non-texte | `None`, entier, décimal, liste | 4 |
| Nom invalide | vide, espaces, tabulation, retour à la ligne, mélange | 5 |
| Nom non-texte | `None`, entier, liste | 3 |
| Représentation | `repr()` | 1 |
| **Total** | | **27** |

## 3. Résultats

**27 tests exécutés : 20 réussis, 7 échoués.**
Les 7 échecs viennent de 2 défauts du code, pas d'erreurs dans les tests.

## 4. Rapport d'anomalies

### Anomalie n°1 : le matricule accepte des valeurs trop longues ou avec des caractères en trop

- **Règle violée :** R4 (« exactement 6 chiffres »)
- **Tests en échec :** `test_matricule_invalide_leve_valueerror` avec `ETU1234567`, `"ETU123456 "` (espace final) et `"ETU123456\n"` (retour à la ligne final)
- **Résultat attendu :** une `ValueError`
- **Résultat obtenu :** l'objet est créé sans erreur
- **Cause probable :** le code utilise `re.match(r"ETU\d{6}", ...)`, qui vérifie seulement le début de la chaîne. Rien n'impose la fin de la chaîne.
- **Correction suggérée :** utiliser `re.fullmatch(r"ETU\d{6}", matricule)`.

### Anomalie n°2 : un nom composé uniquement d'espaces est accepté

- **Règle violée :** R4 (« le nom ne peut pas être composé uniquement d'espaces »)
- **Tests en échec :** `test_nom_vide_ou_espaces_leve_valueerror` avec `"   "`, `"\t"`, `"\n"` et `" \t\n "`
- **Résultat attendu :** une `ValueError`
- **Résultat obtenu :** l'objet est créé, avec `nom == ""` après le `strip()`
- **Cause probable :** le code teste `nom == ""` avant de retirer les espaces.
- **Correction suggérée :** tester `nom.strip() == ""`.

## 5. Couverture de code

Commande utilisée :

```bash
pytest tests/test_etudiant.py --cov=gestnotes.etudiant --cov-branch --cov-report=term-missing
```

Couverture de `etudiant.py` : **___ %** (lignes et branches)

## 6. Conclusion

Les tests couvrent les cas valides, les cas limites et les types incorrects de la règle R4. Ils ont mis en évidence deux défauts de validation, tous deux corrigeables en une ligne.
