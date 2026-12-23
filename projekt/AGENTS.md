# Zasady rozwijania skryptu PLiO

- Pisz po polsku na podstawie materiałów z zajęć. Zachowuj dane liczbowe i układ tematyczny. Łącz powtórzenia i dodawaj odsyłacze do wcześniejszych definicji.
- Do każdego twierdzenia dołącz dowód. Doprecyzuj założenia i omów wyjątki, jeśli pierwotna teza jest za szeroka. Rozwiązuj przykłady krok po kroku, a wyniki sprawdzaj przez podstawienie, oszacowanie lub niezależny rachunek.
- Oryginalne materiały wykładowe pozostają lokalne. Do publicznego repozytorium trafiają opracowanie, źródła LaTeX, własne rysunki i przykłady obliczeniowe.
- Jedyny dokument to `latex/main.tex`. Dziel materiał na rozdziały i sekcje tematyczne, bez oznaczeń poszczególnych wykładów.
- Stosuj PL Roman 12 pkt, stronę A4, czarne klikalne odsyłacze oraz numery stron na dole bez żywej paginy. Po okładce następują strona tytułowa i spis treści. Definicje, fakty, twierdzenia, lematy, wnioski, przykłady i uwagi mają osobne liczniki resetowane na początku rozdziału.
- W rozdziałach o PL zapisuj funkcję celu jako iloczyn wiersza c i kolumny x. W optymalizacji różniczkowej gradient jest kolumną. W tablicach sympleksowych zwracaj uwagę na znaki przy nazwach zmiennych niebazowych.
- Rysunki wstawiaj z katalogu `grafika`. Okładkę wczytuj z `grafika/okladka.png`. Jej pliki robocze pozostają lokalne. Skład wykonuje `kompiluj.ps1`. Sprawdź log, spis treści, odsyłacze, podziały tabel i wzorów oraz wygląd stron po renderowaniu. Po zmianach obliczeń uruchom testy opisane w README.
- W katalogu głównym repozytorium przechowuj jeden aktualny plik `PLiO.pdf` i katalog `projekt`. Nie dołączaj plików roboczych ani archiwalnych materiałów źródłowych.
