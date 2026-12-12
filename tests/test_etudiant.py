"""Tests de la règle R4 : matricule et nom d'un étudiant."""
import pytest

from gestnotes.etudiant import Etudiant


# ---------- Cas valides ----------
def test_etudiant_valide():
    e = Etudiant("ETU123456", "Awa Dossou")
    assert e.matricule == "ETU123456"
    assert e.nom == "Awa Dossou"


def test_email_facultatif_vaut_none():
    assert Etudiant("ETU123456", "Awa").email is None


def test_email_conserve_si_fourni():
    assert Etudiant("ETU123456", "Awa", "awa@ifri.bj").email == "awa@ifri.bj"


def test_nom_enregistre_sans_espaces_autour():
    assert Etudiant("ETU123456", "  Awa  ").nom == "Awa"


# ---------- Matricule invalide ----------
@pytest.mark.parametrize("matricule", [
    "ETU12345",        # 5 chiffres : trop court
    "ETU1234567",      # 7 chiffres : trop long
    "ETU12345A",       # une lettre dans les chiffres
    "etu123456",       # minuscules
    "ABC123456",       # mauvais préfixe
    "123456",          # sans préfixe
    "",                # vide
    " ETU123456",      # espace au début
    "ETU123456 ",      # espace à la fin
    "ETU123456\n",     # retour à la ligne à la fin
])
def test_matricule_invalide_leve_valueerror(matricule):
    with pytest.raises(ValueError):
        Etudiant(matricule, "Awa")


@pytest.mark.parametrize("matricule", [None, 123456, 12.5, ["ETU123456"]])
def test_matricule_non_texte_leve_valueerror(matricule):
    with pytest.raises(ValueError):
        Etudiant(matricule, "Awa")


# ---------- Nom invalide ----------
@pytest.mark.parametrize("nom", ["", "   ", "\t", "\n", " \t\n "])
def test_nom_vide_ou_espaces_leve_valueerror(nom):
    with pytest.raises(ValueError):
        Etudiant("ETU123456", nom)


@pytest.mark.parametrize("nom", [None, 42, ["Awa"]])
def test_nom_non_texte_leve_valueerror(nom):
    with pytest.raises(ValueError):
        Etudiant("ETU123456", nom)


# ---------- Représentation ----------
def test_repr():
    assert repr(Etudiant("ETU123456", "Awa")) == "Etudiant(ETU123456, Awa)"
