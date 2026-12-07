import pytest
from uzytkownik import Uzytkownik
from role import Student
from role import Opiekun
from role import Administrator

def test_prefiks_studenta():
    u = Student("Jan", "jan@test.pl")
    assert u._id.startswith("S-")

def test_prefiks_opiekuna():
    u = Opiekun("Jan", "jan@test.pl")
    assert u._id.startswith("O-")


def test_prefiks_administrator():
    u = Administrator("Jan", "jan@test.pl")
    assert u._id.startswith("A-")

@pytest.mark.parametrize("rola, komunikat", [(Student, False),
                                             (Opiekun, True),
                                             (Administrator, True)])

def test_moze_zarzadzac_zgloszeniami(rola, komunikat):
    u = rola("Zygmunt", "Zygmunt12@test.pl")
    assert u.moze_zmieniac_status() == komunikat

@pytest.mark.parametrize("rola, komunikat", [(Student, False),
                                             (Opiekun, False),
                                             (Administrator, True)])

def test_moze_zarzadzac_uzytkownikami(rola, komunikat):
    u = rola("Zygmunt", "Zygmunt12@test.pl")
    assert u.moze_zarzadzac_uzytkownikami() == komunikat


@pytest.mark.parametrize("rola", [(Student),
                                             (Opiekun),
                                             ])

def test_dezaktywowanie_przez_role1(rola):
    t = Student("Jan", "jan@test.pl")
    stare_t = t.aktywny
    u = rola("Zygmunt", "Zygmunt12@test.pl")
    with pytest.raises(PermissionError, match="Brak możliwości zmiany stanu użytkownika."):
        t.dezaktywuj(u)
    assert t.aktywny == stare_t


def test_dezaktywowanie_przez_role2():
    t = Student("Jan", "jan@test.pl")
    stare_t = t.aktywny
    u = Administrator("Zygmunt", "Zygmunt12@test.pl")
    t.dezaktywuj(u)
    assert not t.aktywny == stare_t


@pytest.mark.parametrize("rola", [(Student),
                                             (Opiekun),
                                             ])

def test_aktywowanie_przez_role1(rola):
    t = Student("Jan", "jan@test.pl")
    admin = Administrator("Przemysław", "Przemek@test.pl")
    t.dezaktywuj(admin)
    stare_t = t.aktywny
    u = rola("Zygmunt", "Zygmunt12@test.pl")
    with pytest.raises(PermissionError, match="Brak możliwości zmiany stanu użytkownika."):
        t.aktywuj(u)
    assert t.aktywny == stare_t


def test_aktywowanie_przez_role2():
    t = Student("Jan", "jan@test.pl")
    admin = Administrator("Przemysław", "Przemek@test.pl")
    t.dezaktywuj(admin)
    stare_t = t.aktywny
    u = Administrator("Zygmunt", "Zygmunt12@test.pl")
    t.aktywuj(u)
    assert not t.aktywny == stare_t

def test_dezaktywowanie_samego_siebie():
    u = Administrator("Przemysław", "Przemek@test.pl")
    stara_aktywnosc = u.aktywny
    with pytest.raises(PermissionError, match="Administrator nie może sam siebie usunąć."):
        u.dezaktywuj(u)
    assert stara_aktywnosc == u.aktywny


def test_dezaktywowany_administrator_dezaktywuje():
    u = Administrator("Przemysław", "Przemek@test.pl")
    admin = Administrator("Zbysław", "Zbyszek@test.pl")
    u.dezaktywuj(admin)
    t = Student("Jan", "jan@test.pl")
    stara_aktywnosc = t.aktywny
    with pytest.raises(PermissionError, match="Dezaktywowany administrator nie ma uprawnień."):
        t.dezaktywuj(u)
    assert stara_aktywnosc == t.aktywny


def test_dezaktywowany_administrator_aktywuje():
    u = Administrator("Przemysław", "Przemek@test.pl")
    admin = Administrator("Zbysław", "Zbyszek@test.pl")
    u.dezaktywuj(admin)
    t = Student("Jan", "jan@test.pl")
    t.dezaktywuj(admin)
    stara_aktywnosc = t.aktywny
    with pytest.raises(PermissionError, match="Dezaktywowany administrator nie ma uprawnień."):
        t.aktywuj(u)
    assert stara_aktywnosc == t.aktywny


@pytest.fixture(autouse=True)
def reset_licznika():
    Uzytkownik._licznik = 0

def test_wspolny_licznik_dla_wszystkich_rol():
    u = Student("Jan", "jan@test.pl")
    o = Opiekun("Bartłomiej", "Bartek44@test.pl")
    a = Administrator("Przemysław", "Przemek@test.pl")

    assert u.id == "S-001"
    assert o.id == "O-002"
    assert a.id == "A-003"


def test_str_nieaktywnego():
    t = Student("Jan", "jan@test.pl")
    admin = Administrator("Przemysław", "Przemek@test.pl")
    t.dezaktywuj(admin)
    tekst = str(t)
    assert "Nieaktywny" in tekst