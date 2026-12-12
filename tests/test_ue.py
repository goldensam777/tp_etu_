"""
R5 - Unité d'enseignement ue.EC(nom, coefficient, note), ue.UE(code, credits,
ecs)
Une UE contient au moins un EC (élément constitutif). Sa moyenne est la moyenne pondérée des
notes de ses EC. Une UE est validée si sa moyenne est supérieure ou égale à 10 et si aucune
note d'EC n'est strictement inférieure à 5 (note éliminatoire). Coefficients et crédits doivent être
strictement positifs.
"""

import pytest

from gestnotes.ue import EC, UE, Semestre


@pytest.mark.parametrize(
    "moyenne, note_ec, resultat",
    [
        (10, 5, True),
        (10, 4.99, False),
        (9.99, 5, False),
        (9.99, 4.99, False),
    ],
)
def test_table_decision_r5(moyenne, note_ec, resultat):
    ec = EC("EC", 1, note_ec)
    ue = UE("TEST", 3, [ec])

    ue.moyenne = lambda: moyenne

    assert ue.est_validee() is resultat


def test_une_ec_est_eliminatoire_si_note_strictement_inferieure_a_5():
    ue = UE("TEST", 3, [EC("EC", 1, 4.99)])

    assert ue.a_note_eliminatoire() is True


def test_note_egalement_a_5_n_est_pas_eliminatoire():
    ue = UE("TEST", 3, [EC("EC", 1, 5)])

    assert ue.a_note_eliminatoire() is False


def test_coefficients_et_credits_strictement_positifs():
    with pytest.raises(ValueError):
        EC("EC", 0, 10)

    with pytest.raises(ValueError):
        UE("TEST", 0, [EC("EC", 1, 10)])


def test_semestre_valide(ue_maths, ue_info):
    semestre = Semestre([ue_maths, ue_info])

    assert semestre.est_valide() is True
    assert semestre.credits_obtenus() == 15


def test_semestre_valide_par_compensation():
    ue1 = UE("UE1", 3, [EC("EC1", 1, 9)])
    ue2 = UE("UE2", 2, [EC("EC2", 1, 11)])

    semestre = Semestre([ue1, ue2])

    assert semestre.moyenne() == 9.8
    assert semestre.est_valide() is False


def test_semestre_refuse_si_une_ue_est_sous_8():
    ue1 = UE("UE1", 3, [EC("EC1", 1, 7)])
    ue2 = UE("UE2", 2, [EC("EC2", 1, 15)])

    semestre = Semestre([ue1, ue2])

    assert semestre.est_valide() is False
    assert semestre.credits_obtenus() == 2


def test_semestre_refuse_si_moyenne_insuffisante():
    semestre = Semestre([
        UE("UE1", 3, [EC("EC1", 1, 9)]),
        UE("UE2", 2, [EC("EC2", 1, 9)]),
    ])

    assert semestre.est_valide() is False
    assert semestre.credits_obtenus() == 0


# R5 — Contraintes de construction
def test_une_ue_doit_contenir_au_moins_un_ec():
    with pytest.raises(ValueError, match="au moins un EC"):
        UE("INF0000", 3, [])


# R6 — Contraintes de construction
def test_un_semestre_doit_contenir_au_moins_une_ue():
    with pytest.raises(ValueError, match="au moins une UE"):
        Semestre([])


