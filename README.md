# System zgłoszeń awarii w laboratorium

Projekt uczelniany: serwis do zgłaszania usterek sprzętu laboratoryjnego, z rolami użytkowników, statusami zgłoszeń i historią zmian.

## Wersja 0.1.0

Ta wersja zawiera warstwę użytkowników:

- abstrakcyjna klasa `Uzytkownik` z automatycznie nadawanym ID (wspólny licznik z prefiksem roli, np. `S-001`, `O-002`, `A-003`),
- walidacja nazwy i adresu e-mail,
- role `Student`, `Opiekun` i `Administrator` (administrator rozszerza opiekuna),
- uprawnienia realizowane przez polimorfizm,
- aktywacja i dezaktywacja użytkowników (tylko przez aktywnego administratora),
- demonstracja działania w `src/main.py`,
- testy jednostkowe w pytest.

## Platforma

- system: Windows, Linux lub macOS,
- Python 3.12 lub nowszy.

Sprawdzenie wersji Pythona:

```
python --version
```

Na Linuksie i macOS polecenie może nazywać się `python3`.

## Instalacja

W głównym folderze projektu:

```
python -m pip install -r requirements.txt
```

Zależności są potrzebne tylko do uruchamiania testów. Sama demonstracja korzysta wyłącznie z biblioteki standardowej.

## Uruchomienie

W głównym folderze projektu:

```
python src/main.py
```

Program tworzy użytkowników każdej roli, pokazuje ich uprawnienia, dezaktywuje i aktywuje użytkownika oraz prezentuje obsługę błędów (brak uprawnień, niepoprawne dane).

## Testy

```
python -m pytest -v
```

Testy uruchamiają się też automatycznie na GitHubie (GitHub Actions) przy każdym pushu do gałęzi `main` i przy Pull Requestach.

## Struktura projektu

```
src/
  uzytkownik.py   klasa bazowa Uzytkownik
  role.py         klasy Student, Opiekun, Administrator
  main.py         demonstracja działania
tests/
  test_uzytkownik.py
  test_role.py
.github/workflows/
  testy.yml       pipeline testowy
```

## Planowane

- statusy zgłoszeń i dozwolone przejścia między nimi,
- klasa `Zgloszenie` i historia zmian,
- własne wyjątki,
- rejestr użytkowników i zgłoszeń,
- warstwa REST i prosty interfejs webowy.