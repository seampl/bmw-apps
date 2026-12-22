# RideTube — etap integracji

Źródło: https://github.com/JustAnotherPU/ridetube/tree/v0.7.4 (GPL-3.0-or-later). Kandydat: aplikacja 0.7.4, usługa 0.5.15. Manifest aplikacji przewiduje język polski. Własne pakiety aplikacji, usługi i Node.js wymagają osobnego sprawdzenia; MGU Store zapewnia również mgu-render, mgu-deploy, mgu-python, mgu-inputgate i dostęp do internetu przez mgu-uplink.

Na 22.12.2026 API GitHub nie zwróciło assetów wydania v0.7.4. Nie importujemy niezweryfikowanych plików i nie zmieniamy istniejących wersji ani katalogu dla testerów. Kandydat ma status pending, więc nie jest instalowalny z naszej dystrybucji.

## Kryteria odbioru

- Zweryfikowany katalog wydania schema 2 z niezmiennym tagiem, SHA256 katalogu oraz dokładną listą identyfikatorów i wersji aplikacji i jej własnych narzędzi.
- Obraz wyłącznie na postoju; dźwięk w ruchu. Sprawdzić również nieznany stan pojazdu, restart, utratę sygnału oraz przejścia stanów na benchu.
- Przegląd licencji i dostępności kodu źródłowego dla dystrybuowanych komponentów, w tym zależności.
- Test instalacji na postoju, uruchomienia, logowania, dźwięku, obrazu, odtwarzania offline oraz odinstalowania.
- Regresja Cockpit+, Speed Limit PL i Cluster Info PL: mapa, temperatury, karty manewrów, ostrzeżenia audio i działanie po restarcie.
- Bez automatycznego podnoszenia wersji wspólnych komponentów; zweryfikować zależności z raportem wydania.

Import dodatkowego katalogu jest nieaktywny do momentu przeglądu i przypięcia zweryfikowanego wydania. Publikacja nadal podlega dotychczasowym flagom i procedurze.
