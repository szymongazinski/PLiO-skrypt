"""Eksperymenty z wykładu 11. Uruchom: python optymalizacja.py [--wykresy]."""

import argparse
import numpy as np


def kwadratowa(p):
    x, y = p
    return (x - 1)**2 + (y - 2)**2 + 3


def trygonometryczna(p):
    x, y = p
    return np.sin(x) + np.cos(y)


def wielomian(p):
    x, y = p
    return 2*x*x - 1.05*x**4 + x**6/6 + x*y + y*y


def wykladnicza(p):
    return np.sum(np.exp(p) - p)


def grad_kwadratowej(p):
    return 2 * (np.asarray(p) - [1, 2])


def grad_trygonometrycznej(p):
    x, y = p
    return np.array([np.cos(x), -np.sin(y)])


def grad_wielomianu(p):
    x, y = p
    return np.array([4*x - 4.2*x**3 + x**5 + y, x + 2*y])


def grad_wykladniczej(p):
    return np.exp(p) - 1


FUNKCJE = {
    "kwadratowa": (kwadratowa, grad_kwadratowej),
    "trygonometryczna": (trygonometryczna, grad_trygonometrycznej),
    "wielomian": (wielomian, grad_wielomianu),
    "wykladnicza": (wykladnicza, grad_wykladniczej),
}

START = [(-1, -1), (2, 2), (10.5, 20 + np.sqrt(3)/2)]


def oceny(f, punkty):
    """Obsługuje zarówno wartości skalarne, jak i wektory gradientu."""
    return np.asarray([f(p) for p in punkty])


def proby(f, start=(1, 1), krok=1000., eps=1e-6, baza=None, ziarno=11,
          limit=10000):
    """Kroki próbne Hooke'a–Jeevesa. Zwraca zaakceptowane punkty i liczbę obiegów."""
    x = np.array(start, dtype=float)
    b = np.eye(len(x)) if baza is None else np.asarray(baza, dtype=float)
    if b.shape != (len(x), len(x)) or np.linalg.matrix_rank(b) != len(x):
        raise ValueError("Potrzebna jest baza przestrzeni.")
    if min(krok, eps) <= 0:
        raise ValueError("Krok i tolerancja muszą być dodatnie.")
    kierunki = np.vstack((b, -b))
    rng = np.random.default_rng(ziarno)
    historia = [x]
    k = 0
    while krok >= eps:
        if k >= limit:
            raise RuntimeError("Limit obiegów metody prób.")
        k += 1
        zmiana = False
        for d in rng.permutation(kierunki):
            y = x + krok*d
            if f(y) < f(x):
                x = y
                historia.append(x)
                zmiana = True
        if not zmiana:
            krok /= 2
    return np.array(historia), k


def krok_sympleksu(f, punkty):
    """Wykonuje jedną operację na uporządkowanym sympleksie."""
    X = np.array(punkty, dtype=float, copy=True)
    a, b, w = f(X[0]), f(X[-2]), f(X[-1])
    c = X[:-1].mean(axis=0)
    d = c - X[-1]
    xr = c + d
    r = f(xr)
    if r < a:
        xs = c + 2*d
        if f(xs) < r:
            X[-1] = xs
            return X, "ekspansja"
        X[-1] = xr
        return X, "odbicie"
    if r < b:
        X[-1] = xr
        return X, "odbicie"
    if r < w:
        xz = c + d/2
        if f(xz) < r:
            X[-1] = xz
            return X, "kontrakcja zewnętrzna"
    else:
        xw = c - d/2
        if f(xw) < w:
            X[-1] = xw
            return X, "kontrakcja wewnętrzna"
    X[1:] = X[0] + (X[1:] - X[0])/2
    return X, "redukcja"


def nelder_mead(f, punkty=START, eps=.01, limit=10000):
    """Zwraca wszystkie uporządkowane sympleksy i nazwy wykonanych operacji."""
    X = np.array(punkty, dtype=float)
    if X.ndim != 2 or len(X) != X.shape[1] + 1 or eps <= 0:
        raise ValueError("Sprawdź wymiar sympleksu i tolerancję.")
    if np.linalg.matrix_rank(X[1:] - X[0]) < X.shape[1]:
        raise ValueError("Sympleks jest zdegenerowany.")
    historia, kroki = [], []
    for k in range(limit + 1):
        X = X[np.argsort(oceny(f, X), kind="stable")]
        historia.append(X)
        if np.max(np.linalg.norm(X - X[0], axis=1)) < eps:
            return np.array(historia), kroki
        if k == limit:
            break
        X, nazwa = krok_sympleksu(f, X)
        kroki.append(nazwa)
    raise RuntimeError("Limit kroków Neldera–Meada.")


def szukaj_kroku(f, x, d, eps=.001, limit=10000):
    """Szukanie na półprostej. Zero jest dopuszczalne jako sygnał braku postępu."""
    if eps <= 0:
        raise ValueError("Tolerancja musi być dodatnia.")
    t = h = 1.
    for _ in range(limit):
        if h < eps:
            if t > 0 and f(x + t*d) < f(x):
                return t
            return 0.
        if f(x + (t+h)*d) < f(x + t*d):
            t += h
        elif t >= h and f(x + (t-h)*d) < f(x + t*d):
            t -= h
        else:
            h /= 2
    raise RuntimeError("Nie zakończono szukania kroku w zadanym limicie.")


def aktualizacja_bfgs(V, r, s):
    """Macierz przybliżająca odwrotność hesjanu, r = zmiana x, s = zmiana gradientu."""
    iloczyn = s @ r
    if iloczyn <= 0:
        raise ValueError("Niespełniony warunek krzywizny.")
    P = np.eye(len(r)) - np.outer(r, s)/iloczyn
    return P @ V @ P.T + np.outer(r, r)/iloczyn


def gradientowa(f, grad, start=(5, 2), bfgs=False, eps=.01, limit=1000):
    """Metoda najszybszego spadku albo BFGS z początkową macierzą I."""
    if eps <= 0:
        raise ValueError("Tolerancja musi być dodatnia.")
    x = np.array(start, dtype=float)
    V = np.eye(len(x))
    historia = [x]
    for k in range(limit + 1):
        g = grad(x)
        if np.linalg.norm(g) < eps:
            return np.array(historia), "mały gradient"
        if k == limit:
            break
        d = -(V @ g) if bfgs else -g
        t = szukaj_kroku(f, x, d)
        y = x + t*d
        if np.array_equal(x, y):
            return np.array(historia), "brak postępu"
        if bfgs:
            r, s = y - x, grad(y) - g
            if s @ r > 0:
                V = aktualizacja_bfgs(V, r, s)
        x = y
        historia.append(x)
    raise RuntimeError("Limit kroków metody gradientowej.")


def rysuj(punkty, trojkaty):
    import matplotlib.pyplot as plt
    fig, osie = plt.subplots(1, 2, figsize=(10, 5), layout="constrained")
    osie[0].plot(*punkty.T, "o-", markersize=4)
    for X in trojkaty:
        osie[1].plot(*X[[0, 1, 2, 0]].T, linewidth=.9)
    for ax, tytul in zip(osie, ("Kroki próbne", "Metoda Neldera–Meada")):
        ax.set(title=tytul, xlabel="x", ylabel="y", aspect="equal")
        ax.plot(1, 2, "k*", markersize=10, label="minimum")
        ax.legend()
    plt.show()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--wykresy", action="store_true")
    args = parser.parse_args()
    f = kwadratowa
    droga, k = proby(f)
    print("Kroki próbne", droga[-1], f(droga[-1]), k, "obiegów")
    trojkaty, nazwy = nelder_mead(f)
    koniec = trojkaty[-1, 0]
    print("Nelder–Mead", koniec, f(koniec), len(nazwy), "kroków")
    for metoda in (False, True):
        X, powod = gradientowa(f, grad_kwadratowej, bfgs=metoda)
        print("BFGS" if metoda else "Najszybszy spadek", X[-1],
              f(X[-1]), "liczba kroków", len(X)-1, powod)
    if args.wykresy:
        rysuj(droga, trojkaty)
