"""Rattrapage (règle R9 du cahier des charges)."""

from gestnotes.notes import valider_note

SEUIL_RATTRAPAGE = 10


def note_apres_rattrapage(note_s1, note_r=None):
    """Renvoie la note retenue après la session de rattrapage.

    Règle R9 :
    - les deux notes doivent être valides (R1) ;
    - seul un étudiant ayant moins de 10 en session 1 peut passer
      le rattrapage, sinon ValueError ;
    - sans note de rattrapage (None), la note de session 1 est conservée ;
    - la note retenue est la meilleure des deux.
    """
    valider_note(note_s1)
    if note_s1 >= SEUIL_RATTRAPAGE:
        raise ValueError("Seuls les étudiants sous 10 en session 1 peuvent se présenter")
    if note_r is None:
        return note_s1
    return max(note_s1, valider_note(note_r))