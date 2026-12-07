from abc import ABC, abstractmethod

class Uzytkownik(ABC):
    _licznik = 0

    def __init__(self, nazwa: str, email: str):
        self.nazwa = nazwa
        self.email = email
        self._aktywny = True
        Uzytkownik._licznik += 1
        self._id = f"{self._prefiks}-{Uzytkownik._licznik:03d}"



    def __str__(self):
        status_aktywny = "Aktywny" if self.aktywny else "Nieaktywny"
        return f"{type(self).__name__}: {self.nazwa} - {self.id}, {status_aktywny}"



    @property
    @abstractmethod
    def _prefiks(self) -> str:
        ...




    def moze_zarzadzac_uzytkownikami(self):
        return False


    def dezaktywuj(self, sprawdzający):
        if not sprawdzający.moze_zarzadzac_uzytkownikami():
            raise PermissionError("Brak możliwości zmiany stanu użytkownika.")
        if sprawdzający is self:
            raise PermissionError("Administrator nie może sam siebie usunąć.")
        if not sprawdzający.aktywny:
            raise PermissionError("Dezaktywowany administrator nie ma uprawnień.")
        self._aktywny = False


    def aktywuj(self, sprawdzający):
            if not sprawdzający.moze_zarzadzac_uzytkownikami():
                raise PermissionError("Brak możliwości zmiany stanu użytkownika.")
            if not sprawdzający.aktywny:
                raise PermissionError("Dezaktywowany administrator nie ma uprawnień.")
            
            self._aktywny = True



    def moze_zmieniac_status(self):
        return False

    @property
    def id(self):
        return self._id

    @property
    def aktywny(self):
        return self._aktywny

    @property
    def email(self):
        return self._email

    @property
    def nazwa(self):
        return self._nazwa

    @nazwa.setter
    def nazwa(self, wartosc: str):
        if not isinstance(wartosc, str):
            raise TypeError("Nazwa musi być tekstem.")
        wartosc = wartosc.strip()
        if len(wartosc) < 3:
            raise ValueError("Nazwa musi mieć conajmniej 3 znaki.")
        self._nazwa = wartosc

    @email.setter
    def email(self, wartosc: str):
        if not isinstance(wartosc, str):
            raise TypeError("Email musi być tekstem.")
        wartosc = wartosc.strip()
        if wartosc.count("@") != 1:
            raise ValueError("Email musi zawierać dokładnie 1 znak @.")
        miejsce = wartosc.find("@")
        if miejsce == 0 or miejsce == len(wartosc) - 1:
            raise ValueError("Email nie może zaczynać się lub kończyć znakiem @.")
        if "." not in wartosc[miejsce + 1:]:
            raise ValueError("Po znaku @ musi występować kropka.")
        _, domena = wartosc.split("@")
        if domena.startswith(".") or domena.endswith("."):
            raise ValueError("Domena emailu nie może zaczynać się lub kończyć kropką.")
        if ".." in domena:
            raise ValueError("Kropki w domenie emailu nie mogą być przy sobie")
        if any(znak.isspace() for znak in wartosc):
            raise ValueError("Znaki białe nie mogą występować w emailu.")
        self._email = wartosc

    


