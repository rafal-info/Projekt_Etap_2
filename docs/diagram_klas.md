diagram klas – Mieszalnik napoju malinowego

```mermaid
classDiagram
    class ElementInstalacji {
        +str nazwa
        +bool czy_aktywny
        +wlacz()
        +wylacz()
    }

    class Zbiornik {
        +float pojemnosc_max
        +float aktualny_poziom
        +str rodzaj_cieczy
        +dodaj_ciecz(ilosc: float)
        +usun_ciecz(ilosc: float)
        +pobierz_procent() float
    }

    class Pompa {
        +float wydajnosc
        +tlacz(zbiornik_cel: Zbiornik, dt: float)
    }

    class Zawor {
        +float przepustowosc
        +otworz()
        +zamknij()
        +przepusc_ciecz(zrodlo: Zbiornik, cel: Zbiornik, dt: float)
    }

    class Rura {
        +bool czy_plynie
    }

    class Symulacja {
        +Zbiornik zbiornik_woda
        +Zbiornik zbiornik_syrop
        +Zbiornik zbiornik_mieszalnik
        +Pompa pompa_woda
        +Pompa pompa_syrop
        +Zawor zawor_woda
        +Zawor zawor_syrop
        +Zawor zawor_spustowy
        +bool tryb_automatyczny
        +krok_symulacji(dt: float)
        +steruj_automatycznie()
    }

    ElementInstalacji --> Zbiornik
    ElementInstalacji --> Pompa
    ElementInstalacji --> Zawor
    ElementInstalacji --> Rura

    Zbiornik --> Symulacja
    Pompa --> Symulacja
    Zawor --> Symulacja
    Rura --> Symulacja

```
