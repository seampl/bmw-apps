# RideTube — etap integracji

Źródło: https://github.com/JustAnotherPU/ridetube/tree/v0.7.4 (GPL-3.0-or-later). Kandydat: aplikacja 0.7.4, usługa 0.5.15. Manifest aplikacji przewiduje język polski. Własne pakiety aplikacji, usługi i Node.js wymagają osobnego sprawdzenia; MGU Store zapewnia również mgu-render, mgu-deploy, mgu-python, mgu-inputgate i dostęp do internetu przez mgu-uplink.

Na 22.12.2026 wydanie wersjonowane v0.7.4 nie zawiera paczek, lecz osobne wydanie `catalog` zawiera właściwe archiwa. Ich nazwy, rozmiary i SHA256 z API zostały przypięte w `pins.json`. Zestaw obejmuje aplikację, usługę i Node.js; opcjonalnego narzędzia dotykowego renderera nie importujemy. Wymagania z manifestów: mgu-deploy 0.7.0, mgu-python 1.0.2, mgu-render 0.6.11 i mgu-inputgate 1.0.0. Nasz zestaw ma renderer 0.6.26; zgodność funkcjonalna wymaga testu. Kandydat pozostaje pending do weryfikacji archiwów i trybu postoju; katalog testerów pozostaje bez zmian.

## Audyt plików

`python3 audit_ridetube.py --download` pobiera wskazane pliki do katalogu tymczasowego, kontroluje rozmiary i sumy SHA256, identyfikatory oraz wersje wymaganych komponentów. Można też wskazać uprzednio pobrany katalog poleceniem `python3 audit_ridetube.py --input KATALOG`. Audyt techniczny nie jest zgodą na publikację.

## Kryteria odbioru

- Zweryfikowany katalog wydania schema 2 z niezmiennym tagiem, SHA256 katalogu oraz dokładną listą identyfikatorów i wersji aplikacji i jej własnych narzędzi.
- Obraz wyłącznie na postoju; dźwięk w ruchu. Sprawdzić również nieznany stan pojazdu, restart, utratę sygnału oraz przejścia stanów na benchu.
- Przegląd licencji i dostępności kodu źródłowego dla dystrybuowanych komponentów, w tym zależności.
- Test instalacji na postoju, uruchomienia, logowania, dźwięku, obrazu, odtwarzania offline oraz odinstalowania.
- Regresja Cockpit+, Speed Limit PL i Cluster Info PL: mapa, temperatury, karty manewrów, ostrzeżenia audio i działanie po restarcie.
- Bez automatycznego podnoszenia wersji wspólnych komponentów; zweryfikować zależności z raportem wydania.

Import dodatkowego katalogu jest nieaktywny do momentu przeglądu i przypięcia zweryfikowanego wydania. Publikacja nadal podlega dotychczasowym flagom i procedurze.
