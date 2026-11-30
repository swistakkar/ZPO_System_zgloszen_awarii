from role import Student
import pytest
from uzytkownik import Uzytkownik


def test_nowy_uzytkownik_status():
    u = Student("Zygmunt", "zygmunt12@test.pl")
    assert u.aktywny

def test_poprawna_nazwa_zapisana():
    u = Student("Jan", "jan@test.pl")
    assert u.nazwa == "Jan"

def test_poprawna_nazwa_spacja():
    u = Student("  Grzesiu ", "grzes33@test.pl")
    assert u.nazwa == "Grzesiu"

def test_poprawny_email_zapisany():
    u = Student("Zygmunt", "zygmunt12@test.pl")
    assert u.email == "zygmunt12@test.pl"

def test_poprawna_email_spacja():
    u = Student("Grzesiu", "grzes33@test.pl    ")
    assert u.email == "grzes33@test.pl"

def test_nieudana_zmiana_nazwy():
    u = Student("Jan", "jan@test.pl")
    with pytest.raises(ValueError):
        u.nazwa = " "
    assert u.nazwa == "Jan"

def test_udana_zmiana_nazwy():
    u = Student("Jan", "jan@test.pl")
    u.nazwa = "Jasiek"
    assert u.nazwa == "Jasiek"

def test_typu_nazwy():
    with pytest.raises(TypeError):
        Student(123, "zygmunt12@test.pl")

def test_dlugosci_nazwy():
    with pytest.raises(ValueError):
        Student("A1", "zygmunt12@test.pl")

def test_typu_emailu():
    with pytest.raises(TypeError):
        Student("Jan", 123)

@pytest.mark.parametrize("email, komunikat", [("jantest.pl", "Email musi zawierać dokładnie 1 znak @."), ("@jantest.pl", "Email nie może zaczynać się lub kończyć znakiem @."),
                                                 ("jan@testpl","Po znaku @ musi występować kropka."),
                                                 ("jan@.testpl", "Domena emailu nie może zaczynać się lub kończyć kropką."),
                                                 ("jan@test..pl","Kropki w domenie emailu nie mogą być przy sobie"),
                                                 ("ja n@test.pl", "Znaki białe nie mogą występować w emailu."),
                                                 ("jan@", "Email nie może zaczynać się lub kończyć znakiem @."),
                                              ("jan@testpl.", "Domena emailu nie może zaczynać się lub kończyć kropką."),
                                              ("ja\tn@test.pl", "Znaki białe nie mogą występować w emailu.")])
def test_bledny_email_wyrzuca_blad(email, komunikat):
    with pytest.raises(ValueError, match=komunikat):
        Student("abc", email)



def test_nieudana_zmiana_emailu():
    u = Student("Jan", "jan@test.pl")
    with pytest.raises(ValueError):
        u.email = " jan@"
    assert u.email == "jan@test.pl"

def test_udana_zmiana_emailu():
    u = Student("Jan", "jan@test.pl")
    u.email = "jankojan@test.pl"
    assert u.email == "jankojan@test.pl"


def test_nieudana_zmiana_id():
    u = Student("Jan", "jan@test.pl")
    stare_id = u.id
    with pytest.raises(AttributeError):
        u.id = "066"
    assert u.id == stare_id

def test_nieudana_zmiana_aktywnosci():
    u = Student("Jan", "jan@test.pl")
    stara_aktywnosc = u.aktywny
    with pytest.raises(AttributeError):
        u.aktywny = not u.aktywny
    assert u.aktywny == stara_aktywnosc

def test_tworzenia_uzytkownika():
    with pytest.raises(TypeError):
        Uzytkownik("Jan", "jan@test.pl")


def test_str_zawiera_dane():
    u = Student("Jan", "jan@test.pl")
    tekst = str(u)
    assert "Student" in tekst
    assert "Jan" in tekst
    assert u.id in tekst
    assert "Aktywny" in tekst



