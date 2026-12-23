"""Kontrole obliczeń z rozdziału 7. Uruchom: python -m unittest -v."""

import unittest
import numpy as np
from numpy.testing import assert_allclose
import optymalizacja as opt


class TestMetod(unittest.TestCase):
    def test_pochodne(self):
        p = np.array([-.7, .3])
        for f, grad in opt.FUNKCJE.values():
            h = 1e-5
            num = [(f(p+h*d)-f(p-h*d))/(2*h) for d in np.eye(2)]
            assert_allclose(grad(p), num, atol=1e-8)
            self.assertEqual(opt.oceny(grad, [p, p, p]).shape, (3, 2))

    def test_kroki_probne(self):
        for baza in (np.eye(2), [[1, 1], [1, -1]]):
            X, k = opt.proby(opt.kwadratowa, baza=baza)
            self.assertTrue(np.all(np.diff(opt.oceny(opt.kwadratowa, X)) < 0))
            assert_allclose(X[-1], [1, 2], atol=2e-6)
            if np.array_equal(baza, np.eye(2)):
                self.assertEqual(k, 41)
                assert_allclose(X[1:3, 1], [2.953125, 1.9765625])

    def test_piec_operacji(self):
        # x_0=(0,0), x_1=(2,0), x_2=(1,2), c=(1,0).
        X = np.array([[0, 0], [2, 0], [1, 2]], dtype=float)
        for fr, fs, fz, fw, nazwa in [
            (-1, -2, 9, 9, "ekspansja"), (-1, 3, 9, 9, "odbicie"),
            (1, 9, 9, 9, "odbicie"), (3, 9, 2, 9, "kontrakcja zewnętrzna"),
            (5, 9, 9, 2, "kontrakcja wewnętrzna"), (3, 9, 4, 9, "redukcja"),
            (5, 9, 9, 5, "redukcja")
        ]:
            wartosci = {(0, 0): 0, (2, 0): 2, (1, 2): 4, (1, -2): fr,
                        (1, -4): fs, (1, -1): fz, (1, 1): fw}
            Y, operacja = opt.krok_sympleksu(lambda p: wartosci[tuple(p)], X)
            self.assertEqual(operacja, nazwa)
            self.assertEqual(Y.shape, (3, 2))
            if nazwa == "redukcja":
                assert_allclose(Y, X/2)

    def test_nelder_mead(self):
        X, kroki = opt.nelder_mead(opt.kwadratowa)
        self.assertEqual(len(kroki), 21)
        assert_allclose(X[1, 2], [5.5, 10.25+np.sqrt(3)/4])
        assert_allclose(X[-1, 0], [1.00124839, 1.99681364], atol=1e-8)
        self.assertLess(np.max(np.linalg.norm(X[-1]-X[-1, 0], axis=1)), .01)
        self.assertTrue(np.all(np.diff(opt.oceny(opt.kwadratowa, X[:, 0])) <= 0))

    def test_minimum_w_jednym_kroku(self):
        for bfgs in (False, True):
            X, stop = opt.gradientowa(opt.kwadratowa, opt.grad_kwadratowej, bfgs=bfgs)
            self.assertEqual(stop, "mały gradient")
            assert_allclose(X, [[5., 2.], [1., 2.]])

    def test_bfgs(self):
        for r, s in [([-4., 0.], [-8., 0.]), ([1., 2.], [3., 1.])]:
            r, s = np.array(r), np.array(s)
            V = opt.aktualizacja_bfgs(np.eye(2), r, s)
            assert_allclose(V @ s, r)
            assert_allclose(V, V.T)
            self.assertTrue(np.all(np.linalg.eigvalsh(V) > 0))
        with self.assertRaises(ValueError):
            opt.aktualizacja_bfgs(np.eye(2), r, -s)


if __name__ == "__main__":
    unittest.main()
