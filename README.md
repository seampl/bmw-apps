# BMW Apps PL — iDrive 7

Niezależny zestaw rozszerzeń dla BMW z MGU i iDrive 7. Projekt społecznościowy, niepowiązany z BMW. Aktualizacje mają trafiać przez jedno źródło MGU Store; identyfikatory obecnych pakietów pozostają takie same, aby nie tworzyć podwójnych instalacji. Starsze testowe ID wymagają osobnej migracji.

**Status: przygotowanie do zamkniętych testów. Katalog nie został jeszcze opublikowany.** Pierwszy zestaw będzie udostępniony dopiero po weryfikacji paczek, zależności, zgodności licencji i testach na aucie.

## Aplikacje

| Aplikacja | Funkcje |
|---|---|
| Cockpit+ | Mapa CarPlay na cyfrowych zegarach (FullView), konfigurowalna grafika, prędkość, tryb jazdy, ETA, karta manewrów, media, dane podróży i ciśnienia opon. Współdzieli odczyty temperatur i oblicza orientacyjne chłodzenie turbo. |
| Speed Limit PL | Limity prędkości TomTom (własny klucz) i regionalne dane OSM offline, znaki warunkowe, ostrzeżenia z baz kamer. Głos Zuzanny, wybór sygnału, odległości 300–1000 m i głośności 25–100%. Blitzer Live jest eksperymentalny, wyłączony domyślnie i wymaga uprawnionego dostępu oraz internetu. |
| Cluster Info PL | Cztery odczyty (np. olej, płyn chłodzący, skrzynia, dolot), pobieranie świeżych danych z Cockpit+, orientacyjny turbo timer widoczny domyślnie do 20 km/h. W wersji 1.8.4 opcjonalny odstęp od pojazdu, jeśli samochód dostarcza odpowiednie sygnały. |

## Zanim zainstalujesz

Wymagany działający MGU Store, kompatybilny firmware iDrive 7, cyfrowe zegary i właściwe zależności. Nie wszystkie kombinacje wyposażenia są sprawdzone. Nie instaluj konkurencyjnych patchy CarPlay lub renderera jednocześnie. Wykonaj kopię ustawień. Instalację, aktualizacje i konfigurację wykonuj na postoju. Nie traktuj danych limitów, ostrzeżeń ani turbo timera jako gwarancji; obowiązują rzeczywiste znaki i instrukcje samochodu. Funkcje ostrzegania używaj tylko tam, gdzie jest to dozwolone.

## Instalacja (po opublikowaniu katalogu)

W MGU Store dodaj źródło GitHub `seampl/bmw-apps`, typ **Releases**. Zainstaluj wymagane narzędzia i aplikacje zgodnie z zależnościami katalogu. Nie dodawaj jednocześnie starych forków tych samych aplikacji. Jeśli używasz starszego testowego `cluster_info2`, nie jest to ten sam pakiet co `cluster_info`: zapisz ustawienia i wyłącz starą nakładkę przed instalacją nowej. Nie usuwaj automatycznie `cluster_centre2`; może nadal dostarczać temperatury. Nie obniżaj wersji komponentów tylko po to, aby wyrównać je z katalogiem. Po kolejnych wydaniach odśwież katalog i wybierz Update. Wersje są ustalane w `pins.json`; aktualizacja nie zmienia identyfikatorów pakietów.

## Zgłaszanie błędów

Podaj model/rocznik, wersję oprogramowania MGU, wersje trzech aplikacji i komponentów, źródło nawigacji, warunki dzień/noc oraz kroki odtworzenia. Zdjęcia i logi zbieraj na postoju albo przez pasażera. Usuń z logów klucze API, dane kont, VIN i lokalizacje prywatne. Nie publikuj danych innych osób.

## Aktualizacje i źródła

Kod rozwijany osobno: [Cockpit+](https://github.com/seampl/cockpit-plus-pl), [Speed Limit](https://github.com/seampl/idrive7-custom-apps), [Cluster Info](https://github.com/seampl/idrive7-cluster-info). Bazowe projekty: [polski Cockpit+](https://github.com/bmw-apps/cockpit-plus-pl), [Cluster+](https://github.com/chyiz/idrive7-cluster-plus), [idrive-apps / renderer](https://github.com/robertnisipeanu/idrive-apps), [MGU Store](https://github.com/robertnisipeanu/mgu-store), [Cluster Info](https://github.com/eroobeeroo/idrive7-cluster-info). Zachowujemy oryginalne licencje i informacje o autorach. SDK BMW nie jest dołączane. Dane zewnętrzne i głosy mają odrębne warunki; przed udostępnieniem trzeba potwierdzić możliwość redystrybucji lub wyłączyć zewnętrzne zasoby z publicznej paczki.

Katalog składany jest z ustalonych wersji; brak automatycznego pobierania nieprzetestowanych commitów z main. Zmiana pinów uruchamia build i kontrolę sum SHA-256. Publikacja następuje dopiero po jawnej akceptacji. Wymagania z manifestów są zachowane; brakujące zależności muszą być potwierdzone przed wydaniem. Build próbny z 15 grudnia używa Cockpit+ 0.9.39 po pozytywnym teście właściciela auta. Nowe parowanie QR w Speed Limit 1.0.45 jest osobnym kandydatem; pozostaje do sprawdzenia na MGU.

## Pierwszy katalog próbny

| Pakiet | Wersja |
|---|---|
| Cockpit+ (`id7_cockpit_plus`) | 0.9.39 |
| Speed Limit PL (`speed_limit`) | 1.0.44 |
| Cluster Info PL (`cluster_info`) | 1.8.4 |
| Cluster Render | 2.9.12 |
| Waze-on-cluster | 2.9.11 |
| cockpit-fullview | 1.1.0 |
| mgu-render | 0.6.26 |
| Maps on cluster (opcjonalna aplikacja) | 0.7.3 |

Cockpit+ 0.9.39 zawiera nową bazę komponentów natywnych oraz poprawki recovery; wydanie 0.9.37 pozostaje dostępne do przywrócenia. Numery komponentów dystrybucji Cockpit+ nie są numerami upstream.

Zależności spoza katalogu: `mgu-deploy` (MGU Store), `idrive7-renderd` i `mgu-inputgate`. Przed pierwszym wydaniem trzeba potwierdzić ich zgodne wersje oraz test instalacji na postoju.

## Licencje i źródła wersji próbnych

- [Cockpit+ 0.9.39 — kod źródłowy i GPL-3.0](https://github.com/seampl/cockpit-plus-pl/tree/v0.9.39).
- [Speed Limit 1.0.44 — kod źródłowy i GPL-3.0](https://github.com/seampl/idrive7-custom-apps/tree/22fc7ad682e33e7b9e089485592caa6e3c4e838e).
- [Cluster Info 1.8.4 — kod źródłowy i PolyForm Noncommercial 1.0.0](https://github.com/seampl/idrive7-cluster-info/tree/98de4358ee22801265b148af2125a5ae04dab870). Dystrybucja niekomercyjna z zachowaniem wymaganych informacji licencyjnych.

Powyższe nie zastępuje przeglądu licencji komponentów natywnych, danych mapowych, baz kamer i plików głosowych. Do czasu zakończenia przeglądu nie publikujemy pakietów.

## Uruchomienie repozytorium dystrybucyjnego

Pliki `README.md`, `pins.json`, `build.py` i `.github/workflows/release.yml` znajdują się w tym repozytorium. Push buduje katalog próbny, nie publikuje go. Po sprawdzeniu wersji, praw do zasobów, zależności i testów ustaw odpowiednie flagi w `pins.json`; uruchom workflow z `publish=true`. Wydanie ma własny niezmienny tag, a katalog Store jest przełączany dopiero po wysłaniu wszystkich paczek. Kolejna aktualizacja wymaga podbicia wersji zmienionych aplikacji w ich repozytoriach, aktualizacji pinów i zatwierdzenia wydania.
