# Testy przed pierwszym wydaniem

## Kandydat 0.9.39

- [Cockpit+ — osobny branch test/native-0.16.7](https://github.com/seampl/cockpit-plus-pl/tree/test/native-0.16.7)
- [Build kandydata z poprawkami recovery](https://github.com/seampl/cockpit-plus-pl/actions/runs/49430480489) — artefakt `cockpit-native-test-build` dopiero po zakończeniu całego workflow z wynikiem success.
- [Build Speed Limit PL 1.0.44 i Cluster Info PL 1.8.4](https://github.com/seampl/bmw-apps/actions/runs/49429799454) — artefakt `bmw-apps-dist`. Nie instaluj z niego starszego Cockpit+ ani starszych komponentów natywnych.

| Pakiet | Oczekiwana wersja kandydata |
|---|---|
| id7_cockpit_plus | 0.9.39 |
| cluster-render | 2.9.12 |
| waze-on-cluster | 2.9.11 |
| robertn_waze_cluster (opcjonalny) | 0.7.3 |
| cockpit-fullview | 1.1.0 |
| speed_limit | 1.0.44 |
| cluster_info | 1.8.4 |

Przed instalacją zapisz listę rzeczywistych ID, wersji i źródeł z MGU Store oraz kopię ustawień; sprawdź możliwość przywrócenia działającego zestawu. W szczególności sprawdź `cluster_info2` / `cluster_info`, pozostaw `cluster_centre2`, jeżeli dostarcza temperatury, oraz potwierdź zgodność `idrive7-renderd`, `mgu-inputgate` i `mgu-deploy`. Nie instaluj dwóch nakładek Cluster Info jednocześnie. Nie wymuszaj downgrade'u. Nie aktualizuj ani nie usuwaj działającego MGU Store na potrzeby tego testu.

Test bez publikacji katalogu: pobierz zakończony artefakt GitHub Actions, rozpakuj. MGU Store obsługuje lokalne repo USB; użyj udokumentowanego polecenia `usb-repo` z folderem nowego katalogu i wyłącznie paczkami Speed Limit oraz Cluster Info ze starszego artefaktu. Zobacz [instrukcję instalatora](https://github.com/robertnisipeanu/mgu-store/blob/37702a880f1ed5fd346f4c944127fb276920be9c/deploy/README.md#usb-repo). Przed zmianami potwierdź obsługę USB w zainstalowanej wersji Store oraz dostępność kopii przywracania. Instaluj na postoju.

## Scenariusze

- [ ] Start po uśpieniu auta i restart iDrive; fabryczne wskazania oraz Store działają.
- [ ] FullView: Waze, Google Maps i Apple Maps, rozpoczęcie i zakończenie prowadzenia, brak duplikacji manewrów, poprawne ETA, przebieg, dzień/noc.
- [ ] Odczyty OIL/COOL/GEAR/IAT, brak udawanych wartości po utracie danych, poprawne uśpienie auta; bez radaru wskaźnik odstępu wyłączony.
- [ ] TomTom online, OSM offline, powrót internetu, zapis konfiguracji po restarcie.
- [ ] Ostrzeżenia dźwiękowe tylko tam, gdzie dozwolone; powrót głośności muzyki.
- [ ] Brak konfliktów nakładek, zawieszeń, utraty aplikacji lub błędów recovery; zachowane fabryczne wskazania i możliwość rollbacku.

Testy przeprowadzać na postoju tam, gdzie to możliwe; obserwacje podczas jazdy przez pasażera. W razie problemu z fabrycznymi wskazaniami przerwać test i przywrócić działający zestaw.

## TomTom

Każdy tester może korzystać z własnego konta [MyTomTom](https://my.tomtom.com/) i własnego klucza z API & SDK Keys. [Instrukcja TomTom](https://docs.tomtom.com/platform/documentation/my-tomtom/how-to-get-a-tomtom-api-key). Wymagany Reverse Geocoding API; tryb OSM offline nie wymaga klucza. W Speed Limit wybierz Pair via phone (no QR), wprowadź dwa kody na stronie wskazanej przez aplikację i własny klucz, następnie Test connection (parked). Parowanie korzysta z zewnętrznego przekaźnika wiadomości z szyfrowaniem i wygasa po 3 minutach. Alternatywa: import tomtom-key.txt z USB lub ręczne wpisanie; nie udostępniaj klucza i nie zostawiaj pliku na wspólnym pendrivie. Sprawdzaj zużycie w panelu TomTom. Limity mogą zależeć od planu.

## Warunki publikacji

Sukces całego buildu, test na samochodzie, zgodność zależności, identyfikatorów i licencji (w tym plików głosowych i baz danych) oraz zachowanie możliwości powrotu. Wspólny katalog nadal nieopublikowany. Udostępnić dokładnie przetestowane paczki, nie automatycznie nowy HEAD.
