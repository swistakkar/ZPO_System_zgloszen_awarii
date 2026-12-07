from uzytkownik import Uzytkownik

class Student(Uzytkownik):

    @property
    def _prefiks(self) -> str:
        return "S"



class Opiekun(Uzytkownik):

    @property
    def _prefiks(self) -> str:
        return "O"


    def moze_zmieniac_status(self):
        return True



class Administrator(Opiekun):

    @property
    def _prefiks(self) -> str:
        return "A"

    def moze_zarzadzac_uzytkownikami(self):
        return True
