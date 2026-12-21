# BMW Apps PL — iDrive 7

Niezależny zestaw rozszerzeń dla BMW z MGU i iDrive 7. Projekt społecznościowy, niepowiązany z BMW. Aktualizacje mają trafiać przez jedno źródło MGU Store; identyfikatory obecnych pakietów pozostają takie same, aby nie tworzyć podwójnych instalacji. Starsze testowe ID wymagają osobnej migracji.

**Wydanie dla testerów • Cockpit+ 0.9.39 / Speed Limit PL 1.0.46 / Cluster Info 1.8.4**

W Speed Limit PL włącz wyświetlanie na zegarach i ostrzeżenia. Mapa Polski, fotoradary i 230 kierunkowych wjazdów OPP działają offline. Ostrzeżenie dotyczy wjazdu, bez obliczania średniej. Baza OSM z 20.12.2026 nie potwierdza aktywności wszystkich urządzeń. TomTom wymaga klucza API i połączenia internetowego MGU.

## Aplikacje

| Aplikacja | Funkcje |
|---|---|
| Cockpit+ | Mapa CarPlay na cyfrowych zegarach (FullView), konfigurowalna grafika, prędkość, tryb jazdy, ETA, karta manewrów, media, dane podróży i ciśnienia opon. Współdzieli odczyty temperatur i oblicza orientacyjne chłodzenie turbo. |
| Speed Limit PL | Limity prędkości TomTom (własny klucz) i regionalne dane OSM offline, znaki warunkowe, ostrzeżenia z baz kamer. Głos Zuzanny, wybór sygnału, odległości 300–1000 m i głośności 25–100%. Blitzer Live jest eksperymentalny, wyłączony domyślnie i wymaga uprawnionego dostępu oraz internetu. |
| Cluster Info PL | Cztery odczyty (np. olej, płyn chłodzący, skrzynia, dolot), pobieranie świeżych danych z Cockpit+, orientacyjny turbo timer widoczny domyślnie do 20 km/h. W wersji 1.8.4 opcjonalny odstęp od pojazdu, jeśli samochód dostarcza odpowiednie sygnały. |

## Zanim zainstalujesz

Wymagany działający MGU Store, kompatybilny firmware iDrive 7, cyfrowe zegary i właściwe zależności. Nie wszystkie kombinacje wyposażenia są sprawdzone. Nie instaluj konkurencyjnych patchy CarPlay lub renderera jednocześnie. Wykonaj kopię ustawień. Instalację, aktualizacje i konfigurację wykonuj na postoju. Nie traktuj danych limitów, ostrzeżeń ani turbo timera jako gwarancji; obowiązują rzeczywiste znaki i instrukcje samochodu. Funkcje ostrzegania używaj tylko tam, gdzie jest to dozwolone.

## Instalacja (po opublikowaniu katalogu)

W MGU Store zaloguj się do GitHuba z dostępem do prywatnego repozytorium i dodaj `seampl/bmw-apps`, typ **Releases**. Najpierw sprawdź listę aplikacji, wersje i przypisane źródła, bez odinstalowywania działających komponentów. MGU Store pamięta źródło instalacji: pakiet z tym samym ID z innego źródła może być zablokowany, a usunięcie samego źródła nie przenosi własności pakietu. Migrację przeprowadź osobno po wykonaniu kopii ustawień i potwierdzeniu możliwości rollbacku. Nie instaluj zdublowanych nakładek. Jeśli używasz starszego testowego `cluster_info2`, nie jest to ten sam pakiet co `cluster_info`: zapisz ustawienia i wyłącz starą nakładkę przed instalacją nowej. Nie usuwaj automatycznie `cluster_centre2`; może nadal dostarczać temperatury. Nie obniżaj wersji komponentów tylko po to, aby wyrównać je z katalogiem. Po kolejnych wydaniach odśwież katalog i wybierz Update. Wersje są ustalane w `pins.json`; aktualizacja nie zmienia identyfikatorów pakietów.

## Zgłaszanie błędów

Podaj model/rocznik, wersję oprogramowania MGU, wersje trzech aplikacji i komponentów, źródło nawigacji, warunki dzień/noc oraz kroki odtworzenia. Zdjęcia i logi zbieraj na postoju albo przez pasażera. Usuń z logów klucze API, dane kont, VIN i lokalizacje prywatne. Nie publikuj danych innych osób.

## Aktualizacje i źródła

Kod rozwijany osobno: [Cockpit+](https://github.com/seampl/cockpit-plus-pl), [Speed Limit](https://github.com/seampl/idrive7-custom-apps), [Cluster Info](https://github.com/seampl/idrive7-cluster-info). Bazowe projekty: [polski Cockpit+](https://github.com/bmw-apps/cockpit-plus-pl), [Cluster+](https://github.com/chyiz/idrive7-cluster-plus), [idrive-apps / renderer](https://github.com/robertnisipeanu/idrive-apps), [MGU Store](https://github.com/robertnisipeanu/mgu-store), [Cluster Info](https://github.com/eroobeeroo/idrive7-cluster-info). Zachowujemy oryginalne licencje i informacje o autorach. SDK BMW nie jest dołączane. Dane zewnętrzne i głosy mają odrębne warunki; przed udostępnieniem trzeba potwierdzić możliwość redystrybucji lub wyłączyć zewnętrzne zasoby z publicznej paczki.

Katalog składany jest z ustalonych wersji; brak automatycznego pobierania nieprzetestowanych commitów z main. Zmiana pinów uruchamia build i kontrolę sum SHA-256. Publikacja następuje dopiero po jawnej akceptacji. Wymagania z manifestów są zachowane; brakujące zależności muszą być potwierdzone przed wydaniem. Build próbny z 15 grudnia używa Cockpit+ 0.9.39 po pozytywnym teście właściciela auta. Speed Limit 1.0.45 zawiera nowe parowanie QR i zachowuje działające parowanie dwoma kodami; QR i automatyczne uzupełnianie sesji na stronie potwierdzono w samochodzie 16 grudnia 2026. Odczyt odstępu w Cluster Info 1.8.4 również potwierdzono w M340i bez radaru ACC.

## Katalog testerów

| Pakiet | Wersja |
|---|---|
| Cockpit+ (`id7_cockpit_plus`) | 0.9.39 |
| Speed Limit PL (`speed_limit`) | 1.0.46 |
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
- [Speed Limit 1.0.46 — kod źródłowy i GPL-3.0](https://github.com/seampl/idrive7-custom-apps/tree/9412f6a88ab54715ac834881488a2f4c36355160).
- [Cluster Info 1.8.4 — kod źródłowy i PolyForm Noncommercial 1.0.0](https://github.com/seampl/idrive7-cluster-info/tree/98de4358ee22801265b148af2125a5ae04dab870). Dystrybucja niekomercyjna z zachowaniem wymaganych informacji licencyjnych.

Powyższe nie zastępuje przeglądu licencji komponentów natywnych, danych mapowych, baz kamer i plików głosowych. Do czasu zakończenia przeglądu nie publikujemy pakietów publicznie.

## Uruchomienie repozytorium dystrybucyjnego

Pliki `README.md`, `pins.json`, `build.py` i `.github/workflows/release.yml` znajdują się w tym repozytorium. Push buduje katalog próbny, nie publikuje go. Po sprawdzeniu wersji, praw do zasobów, zależności i testów ustaw odpowiednie flagi w `pins.json`; uruchom workflow z `publish=true`. Wydanie ma własny niezmienny tag, a katalog Store jest przełączany dopiero po wysłaniu wszystkich paczek. Kolejna aktualizacja wymaga podbicia wersji zmienionych aplikacji w ich repozytoriach, aktualizacji pinów i zatwierdzenia wydania.

## Test wewnętrzny

1. W ustawieniach GitHuba ustaw to repozytorium jako **Private**.
2. W Actions uruchom **BMW Apps PL — internal test release** (`main`). Workflow wymaga prywatnego repozytorium, sprawdza pakiety i zależności oraz publikuje katalog z adresami pobierania przez uwierzytelnione API GitHuba.
3. W MGU Store użyj konta GitHub mającego dostęp do repozytorium (Settings → Accounts). Dodaj jedno źródło `seampl/bmw-apps` typu Releases. Najpierw sprawdź sam katalog; migracja już zainstalowanych komponentów może wymagać osobnej procedury.
4. Na postoju sprawdź parowanie QR, uruchomienie aplikacji, restart iDrive i zachowanie ustawień.

Nie zmieniaj widoczności na publiczną, gdy repozytorium zawiera prywatne wydania. Niekomercyjny charakter testów nie zastępuje zgody na dalsze rozpowszechnianie zewnętrznych zasobów.
