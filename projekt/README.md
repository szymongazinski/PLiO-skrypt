# Programowanie liniowe i optymalizacja

[Otwórz skrypt w PDF](../PLiO.pdf)

Skrypt z wykładów dr. inż. Wojciecha Połowczuka opracowany przez Szymona Gazińskiego. Spis treści i zakładki w PDF prowadzą do rozdziałów i sekcji. [Informacje organizacyjne](latex/strony/organizacja.tex) z początku kursu znajdują się w dodatku.

## Rozdziały

1. [Programowanie liniowe](latex/rozdzialy/01-programowanie.tex) — funkcja celu, równoważne postacie zadania, istnienie optimum i metoda graficzna.
2. [Algorytm sympleks](latex/rozdzialy/02-sympleks.tex) — baza, piwotyzacja, obie fazy, reguła Blanda i rozpoznawanie wyników po tablicy.
3. [Dualność](latex/rozdzialy/03-dualnosc.tex) — oszacowania, warunki komplementarności i silna dualność.
4. [Programowanie całkowitoliczbowe](latex/rozdzialy/04-calkowitoliczbowe.tex) — relaksacja, metoda podziału i ograniczeń, zadania mieszane.
5. [Modele liniowe i metoda Gomory’ego](latex/rozdzialy/05-modele.tex) — transport, zapasy, harmonogramy i cięcia.
6. [Teoria gier i programowanie dynamiczne](latex/rozdzialy/06-gry.tex) — równowaga Nasha, minimaks, drzewa gier, sklejanie par i przeszukiwanie stanów.
7. [Optymalizacja bez ograniczeń](latex/rozdzialy/07-optymalizacja.tex) — warunki ekstremum, kierunki spadku i [metody obliczeniowe](latex/rozdzialy/07-metody.tex).

Tam, gdzie materiały zapowiadały obliczenia na tablicy, opracowano własny przebieg rachunków. Wykorzystano przy tym dane i funkcje z zajęć wszędzie, gdzie były podane.

## Jak sprawdzić wynik

- **Produkcja odzieży.** Przykład 1.1 wyjaśnia różnicę między optimum ciągłym a całkowitoliczbowym. W rozdziale 2 ten sam plan otrzymujemy z tablicy sympleksowej, a w rozdziale 3 wyceniamy ograniczenia za pomocą zmiennych dualnych.
- **Dualność.** Dwa przykłady z ograniczeniem zerowym pokazują, kiedy przy sprzecznym zadaniu prymalnym zadanie dualne jest nieograniczone, a kiedy samo jest sprzeczne.
- **Cięcia.** W rozdziale 5 można prześledzić dwa kolejne cięcia i sprawdzić, dlaczego proste zaokrąglanie współczynników nie działa przy ciągłych zmiennych niebazowych.
- **Metody numeryczne.** [Program w Pythonie](przyklady/optymalizacja.py) odtwarza obliczenia z rozdziału 7. Używa ujemnego gradientu przy dodatnim kroku, rozdziela przypadki kontrakcji w metodzie Neldera–Meada i używa iloczynów zewnętrznych w BFGS.

## Uruchamianie obliczeń

W katalogu `projekt/przyklady` uruchom poniższe polecenia. Do samych obliczeń i testów wystarczy Python 3 z NumPy. Opcja `--wykresy` korzysta dodatkowo z Matplotlib.

```sh
python optymalizacja.py
python optymalizacja.py --wykresy
python -m unittest -v
```

Dla funkcji kwadratowej ze startem podanym na zajęciach kroki próbne kończą się po 41 obiegach, a metoda Neldera–Meada po 21 operacjach. Najszybszy spadek i BFGS osiągają minimum w punkcie (1, 2) po jednym kroku. Wartość minimalna wynosi 3.

## Kompilacja skryptu

W systemie Windows uruchom `kompiluj.cmd`. Polecenie `./kompiluj.ps1` w katalogu `projekt` zbuduje skrypt bez otwierania go w czytniku. Potrzebny jest pdfLaTeX z pakietami wymienionymi w [preambule](latex/preambula.tex), polskimi fontami PL i TikZ.

Przy kompilacji ręcznej wykonaj trzy przebiegi `pdflatex main.tex` w katalogu `latex`. Rysunki i okładka są wczytywane bezpośrednio podczas składu. Wszystkie pliki potrzebne do zbudowania skryptu znajdują się w repozytorium.
