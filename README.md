# Projekt_2
Wybór i opis procesu, utworzenie repozytorium, wstępny diagram klas, szkic interfejsu.
# Mieszalnik napoju malinowego

Aplikacja w języku Python (PyQt5) symulująca oraz wizualizująca proces przygotowania napoju malinowego w mieszalniku przemysłowym.

## Opis procesu
Instalacja składa się z trzech zbiorników oraz układu rur, zaworów i pomp:
- Zbiornik 1 (lewy górny): przechowuje wodę, uzupełnianą z sieci przez Pompę 1.
- Zbiornik 2 (prawy górny): przechowuje syrop malinowy, uzupełniany z magazynu przez Pompę 2.
- Zbiornik 3 (dolny środkowy = mieszalnik): miejsce, gdzie łączy się wodę i syrop doprowadzoną rurami przez Zawór 1 oraz Zawór 2, tworząc napój malinowy (opróżniany przez Zawór 3 = spustowy).

### Tryby sterowania
1. Tryb ręczny: użytkownik samodzielnie otwieranie i zamykanie zaworów oraz włączanie/wyłączanie pompy z poziomu interfejsu graficznego.
2. Tryb automatyczny:
   - Gdy poziom cieczy w Zbiorniku 1 lub Zbiorniku 2 spadnie poniżej 20%, odpowiedni zawór dopływowy do mieszalnika zostaje zamknięty, a właściwa pompa uzupełniająca włącza się aż do osiągnięcia 100% napełnienia (osobno dla każdego ze zbiorników).
   - Gdy Zbiornik 3 (mieszalnik) osiągnie 100%, oba zawory dopływowe zostają automatycznie zamknięte.

## Wymagania i uruchomienie
- Python 3.14 lub nowszy
- PyQt5

Instalacja zależności:
```bash
pip install -r requirements.txt
```

Uruchomienie aplikacji:
```bash
python main.py
```

## Dokumentacja
- [diagram klas](docs/diagram_klas.md)
