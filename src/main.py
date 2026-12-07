from role import Student, Opiekun, Administrator

def main():
    print("=== Demonstracja wersji v0.1.0 serwisu ===")

    u = Student("Jan", "janbrzechwa@test.pl")
    t = Opiekun("Kazimierz", "Kazimierzprzerwatetmajer@test.pl")
    a = Administrator("Zygmunt", "Zygmunt12@test.pl")

    tablica = [u, t, a]

    print("Utworzono: ")
    for i in tablica:
        print(i)

    print("Przedstawienie uprawnień każdej roli")
    for element in tablica:
        if element.moze_zmieniac_status() is True:
            print(f"{element.id} może zmieniać status zgłoszenia")
        else:
            print(f"{element.id} nie może zmieniać statusu zgłoszenia")


    for element in tablica:
        if element.moze_zarzadzac_uzytkownikami():
            print(f"{element.id} może zarządzać użytkownikami")
        else:
            print(f"{element.id} nie może zarządzać użytkownikami")

    print("Dezaktywowanie studenta")
    u.dezaktywuj(a)
    print(u)

    print("Aktywowanie studenta")
    u.aktywuj(a)
    print(u)

    print("Administrator próbuje dezaktywować samego siebie")
    try:
        a.dezaktywuj(a)
    except PermissionError as e:
        print("Błąd: ", e)

    
    print("Opiekun próbuje dezaktywować studenta")

    try:
        u.dezaktywuj(t)
    except PermissionError as e:
        print("Błąd:", e)

    print("Próba utworzenia użytkownika ze złym adresem e-mail")
    try:
        Student("janko", "ja nko@test.pl")
    except ValueError as e:
        print("Błąd:", e)

    print("Próba nazwania się liczbą")
    try:
        Opiekun(910, "opiekun12@test.pl")
    except TypeError as e:
        print("Błąd typu:", e)

if __name__ == "__main__":
    main()