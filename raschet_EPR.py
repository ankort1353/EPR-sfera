import numpy as np
from scipy.special import spherical_jn, spherical_yn

C = 3e8  # скор света


class RaschetEPR:
    def __init__(self, D, fmin, fmax, points=500):
        self.r = D / 2  
        self.fmin = fmin
        self.fmax = fmax
        self.points = points

    def rcs_one(self, f):
        lam = C / f
        k = 2 * np.pi / lam
        x = k * self.r  # электрический радиус

        N = int(x + 4 * x ** (1/3) + 10)
        n = np.arange(1, N + 1)

        # фу-я Бесселя
        j = spherical_jn(n, x)
        y = spherical_yn(n, x)
        h = j + 1j * y  # ф-ла 4
        
        j_prev = spherical_jn(n - 1, x)
        y_prev = spherical_yn(n - 1, x)
        h_prev = j_prev + 1j * y_prev

        #ф-лы 2 и 3
        a = j / h
        b = (x * j_prev - n * j) / (x * h_prev - n * h)

        # ф-ла 1
        s = np.sum((-1)**n * (n + 0.5) * (b - a))
        
        rcs = lam**2 / np.pi * abs(s)**2
        return rcs

    def calculate(self): #Расчёт ЭПР
        freq = np.linspace(self.fmin, self.fmax, self.points)
        lam = C / freq
        rcs = np.array([self.rcs_one(f) for f in freq])
        return freq, lam, rcs