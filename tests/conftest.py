import pytest

from gestnotes.ue import EC, UE


@pytest.fixture
def ue_maths():
    return UE("INF3852", 10, [
        EC("Analyse", 2, 12),
        EC("Algèbre", 1, 8),
    ])


@pytest.fixture
def ue_info():
    return UE("INF3853", 5, [
        EC("Programmation", 2, 13),
        EC("Systèmes", 1, 10),
    ])
