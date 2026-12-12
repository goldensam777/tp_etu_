import pytest

from gestnotes.rattrapage import note_apres_rattrapage


@pytest.mark.parametrize("note_s1", [10, 12, 15])
def test_pas_de_rattrapage_si_note_s1_au_moins_10(note_s1):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_s1, 15)
        

@pytest.mark.parametrize("note_s1", [0, 7.5, 9.99])
def test_sans_note_de_rattrapage_la_note_s1_est_conservee(note_s1):
    assert note_apres_rattrapage(note_s1) == note_s1
    

@pytest.mark.parametrize("note_s1, note_r, attendue", [
    (6, 12, 12),   # le rattrapage est meilleur
    (8, 5, 8),     # la session 1 est meilleure
    (9, 9, 9),     # égalité
])
def test_la_note_retenue_est_la_meilleure_des_deux(note_s1, note_r, attendue):
    assert note_apres_rattrapage(note_s1, note_r) == attendue
    

@pytest.mark.parametrize("note_s1", [-1, 21, "8", None, True])
def test_note_s1_invalide_est_refusee(note_s1):
    with pytest.raises(ValueError):
        note_apres_rattrapage(note_s1)


@pytest.mark.parametrize("note_r", [-1, 21, "12", True])
def test_note_de_rattrapage_invalide_est_refusee(note_r):
    with pytest.raises(ValueError):
        note_apres_rattrapage(5, note_r)