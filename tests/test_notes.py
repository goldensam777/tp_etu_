import pytest

from gestnotes.notes import mention
from gestnotes.notes import valider_note, moyenne_ponderee  # imports des fonctions que l'on veut utiliser

@pytest.mark.parametrize("moyenne, attendu", [
    (9.99, "Ajourné"),
    (10, "Passable"),
    (11.99, "Passable"),
    (12, "Assez bien"),
    (13.99, "Assez bien"),
    (14, "Bien"),
    (15.99, "Bien"),
    (16, "Très bien"),
])
def test_mention_aux_valeurs_limites(moyenne, attendu):
    assert mention(moyenne) == attendu

#R1: validation d'un note 

@pytest.mark.parametrize("note",[0,10,19.5,20])#definition des parametres que l'on veut utiliser dans notre fonction
def test_valider_note_accepter(note): #definition de la fonstion
    assert valider_note(note)== note # permet de renvoyer la note si elle est valide

@pytest.mark.parametrize("note",[-1,-0.01,20.5,21,"12",None,True, [15 ]])#vateur interdites et leurs définition et validation
def test_valider_note_refuser(note):
    with pytest.raises(ValueError): #permet de renvoyer une erreur si la note est invalide
        valider_note(note)

# R2: la moyenne pondérée

def test_moyenne_simple():
    assert moyenne_ponderee([10,20],[1,1])== 15.0 #calcule de la moyenne simple 
def test_ponderation():
    assert moyenne_ponderee([10,20],[1,3]) ==17.5
    #verifie que les coefficient pèse bien dans le calcule
def test_nbrdecimalarrondie():
    assert moyenne_ponderee([10,11,11],[1,1,1]) ==10.67
    # verifie qu'il arrondie à deux chiffre après la virgule
def test_moyenne_20_acceptée():
    assert moyenne_ponderee([20,20],[1,1]) == 20.0
    # verifie qu'il accepte 20 de moyenne
@pytest.mark.parametrize("coefs",[[0,1],[-1,1]])
def test_refuser_coefs_negatifs(coefs):
    with pytest.raises(ValueError):
        moyenne_ponderee([10,15],coefs)
        #verifie que les coefs négatifs sont refusés et sont strictemants positifs
def test_refuser_coefs_vide():
    with pytest.raises(ValueError):
        moyenne_ponderee([10,15],[])
        #verifie que les coefs vide sont refusés
def test_refuser_notes_vide():
    with pytest.raises(ValueError):
        moyenne_ponderee([], [1,1])
        #verifie que les notes vide sont refusés
def test_refuser_notes_et_coefs_differents():
    with pytest.raises(ValueError):
        moyenne_ponderee([10,15], [1])
        #verifie que les notes et les coefs doivent avoir le même nombre d'éléments
def test_refuser_notes_negatives():
    with pytest.raises(ValueError):
        moyenne_ponderee([10,-15], [1,1])
        #verifie que les notes négatives sont refusés
def test_refuser_notes_sup_20():
    with pytest.raises(ValueError):
        moyenne_ponderee([10,25], [1,1])
        #verifie que les notes supérieures à 20 sont refusés
def test_refuser_notes_non_numeriques():
    with pytest.raises(ValueError):
        moyenne_ponderee([10,"15"], [1,1])
        #verifie que les notes non numériques sont refusés
def test_refuser_coefs_non_numeriques():
    with pytest.raises(ValueError):
        moyenne_ponderee([10,15], [1,"1"])
        #verifie que les coefs non numériques sont refusés
def test_refuser_notes_non_liste():
    with pytest.raises(ValueError):
        moyenne_ponderee(10, [1,1])
        #verifie que les notes doivent être une liste
def test_refuser_coefs_non_liste():
    with pytest.raises(ValueError):
        moyenne_ponderee([10,15], 1)
        #verifie que les coefs doivent être une liste
def test_refuser_notes_et_coefs_non_liste():
    with pytest.raises(ValueError):
        moyenne_ponderee(10, 1)
        #verifie que les notes et les coefs doivent être une liste
def test_refuser_notes_et_coefs_vide(): 
    with pytest.raises(ValueError):
        moyenne_ponderee([], [])
        #verifie que les notes et les coefs ne peuvent pas être vide
def test_refuser_notes_et_coefs_differents_types():
    with pytest.raises(ValueError):
        moyenne_ponderee([10,15], (1,1))
        #verifie que les notes et les coefs doivent être du même type (liste)
def test_refuser_notes_et_coefs_differents_types_2():
    with pytest.raises(ValueError):
        moyenne_ponderee((10,15), [1,1])
        #verifie que les notes et les coefs doivent être du même type (liste)
def test_une_seule_note_avec_un_seul_coef():
    assert moyenne_ponderee([15], [1]) == 15.0
    #verifie que la moyenne d'une seule note avec un seul coef est la note elle-même
def test_une_seule_note_avec_plusieurs_coefs():
    with pytest.raises(ValueError):
        moyenne_ponderee([15], [1,1])
        #verifie que la moyenne d'une seule note avec plusieurs coefs est refusée
def test_plusieurs_notes_avec_un_seul_coef():
    with pytest.raises(ValueError):
        moyenne_ponderee([15, 20], [1])
        #verifie que la moyenne de plusieurs notes avec un seul coef est refusée
def test_moyenne_ponderee_arrondie_2():
    assert moyenne_ponderee([10, 11, 12], [1, 2, 3]) == 11.5
    #verifie que la moyenne pondérée est arrondie à deux chiffres après la virgule

