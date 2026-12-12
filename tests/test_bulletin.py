import pytest
from unittest.mock import Mock

from gestnotes.bulletin import classement, Bulletin
from gestnotes.etudiant import Etudiant
from gestnotes.ue import EC, UE, Semestre


# ---------- outils ----------
def un_semestre(note):
    """Semestre d'une seule UE (6 crédits) dont la moyenne vaut `note`."""
    return Semestre([UE("INF101", 6, [EC("Algo", 1, note)])])


def adresse_de(appel):
    """Adresse passée à envoyer(), qu'elle soit positionnelle ou nommée."""
    return appel.args[0] if appel.args else appel.kwargs["adresse"]


@pytest.fixture
def etudiant():
    return Etudiant("ETU123456", "Awa Diallo", "awa@univ.edu")


@pytest.fixture
def etudiant_sans_email():
    return Etudiant("ETU654321", "Koffi Adjovi")


# ---------- R7 : classement ----------
def test_classement_liste_vide():
    assert classement([]) == []


def test_classement_trie_par_moyenne_decroissante():
    resultats = [("ETU000001", 12), ("ETU000002", 15)]
    assert classement(resultats) == [(1, "ETU000002", 15), (2, "ETU000001", 12)]


def test_classement_un_seul_etudiant():
    assert classement([("ETU000001", 9)]) == [(1, "ETU000001", 9)]


def test_classement_ex_aequo_saute_le_rang_suivant():
    resultats = [("ETU000001", 15), ("ETU000002", 12),
                 ("ETU000003", 12), ("ETU000004", 10)]
    rangs = [rang for rang, _, _ in classement(resultats)]
    assert rangs == [1, 2, 2, 4]


def test_classement_ex_aequo_en_tete():
    resultats = [("ETU000001", 15), ("ETU000002", 15), ("ETU000003", 10)]
    rangs = [rang for rang, _, _ in classement(resultats)]
    assert rangs == [1, 1, 3]


def test_classement_ordre_dentree_quelconque():
    resultats = [("ETU000001", 10), ("ETU000002", 15), ("ETU000003", 12)]
    attendu = [(1, "ETU000002", 15), (2, "ETU000003", 12), (3, "ETU000001", 10)]
    assert classement(resultats) == attendu


# ---------- R8 : contenu du bulletin ----------
def test_contenu_bulletin_valide(etudiant):
    contenu = Bulletin(etudiant, un_semestre(14)).contenu()
    assert contenu["matricule"] == "ETU123456"
    assert contenu["nom"] == "Awa Diallo"
    assert contenu["moyenne"] == 14
    assert contenu["mention"] == "Bien"
    assert contenu["decision"] == "Validé"


def test_contenu_bulletin_non_valide(etudiant):
    contenu = Bulletin(etudiant, un_semestre(8)).contenu()
    assert contenu["moyenne"] == 8
    assert contenu["mention"] == "Ajourné"
    assert contenu["decision"] == "Non validé"


# ---------- R8 : publication (avec Mock) ----------
def test_publier_envoie_un_seul_email_a_la_bonne_adresse(etudiant):
    service = Mock()
    assert Bulletin(etudiant, un_semestre(14)).publier(service) is True
    service.envoyer.assert_called_once()
    assert adresse_de(service.envoyer.call_args) == "awa@univ.edu"


def test_publier_sans_email_n_envoie_rien(etudiant_sans_email):
    service = Mock()
    assert Bulletin(etudiant_sans_email, un_semestre(14)).publier(service) is False
    service.envoyer.assert_not_called()