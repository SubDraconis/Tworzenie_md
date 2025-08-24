nazwa_projektu = input("Podaj nazwę projektu: ")
wersja = input("Podaj wersję projektu (np. 1.0.0): ")
autor = input("Podaj nazwę autora: ")
opis_projektu = input("Podaj krótki opis projektu: ")
link_do_repozytorium = input("Podaj link do repozytorium (np. GitHub): ")
bibloteka_1 = input("Podaj nazwę pierwszej biblioteki/technologii użytej w projekcie: ")
bibloteka_2 = input("Podaj nazwę drugiej biblioteki/technologii użytej w projekcie: ")
bibloteka_3 = input("Podaj nazwę trzeciej biblioteki/technologii użytej w projekcie: ")

tresc = f"""
# {nazwa_projektu}

**Wersja:** {wersja}
**Autor:** {autor}

## Opis projektu

{opis_projektu}

## Technologie

Poniżej znajduje się lista głównych technologii użytych w projekcie:

- {bibloteka_1}
- {bibloteka_2}
- {bibloteka_3}

## Jak zacząć?

Aby uruchomić projekt lokalnie, postępuj zgodnie z poniższymi krokami:

1. Sklonuj repozytorium:
   ```bash
   git clone {link_do_repozytorium}
    ```
2. Przejdź do katalogu projektu:
    ```bash
    cd {nazwa_projektu}
     ```
3. Zainstaluj wymagane zależności(jeśli są):
    ```bash
    pip install -r requirements.txt
    ```
4. Uruchom aplikację:
    ```bash
    python main.py
    ```
"""


nazwa = "README.md"

with open(nazwa, 'w', encoding='utf-8') as plik:
    plik.write(tresc)

print(f"Plik '{nazwa}' został pomyślnie utworzony!")