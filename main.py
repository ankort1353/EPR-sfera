from chitaem import Chitaem
from raschet_EPR import RaschetEPR
from grafik import Grafik
from zapis import Zapis

VARIANT = 12  # 32-20=12

# читаем XML
D, fmin, fmax = Chitaem("task_rcs_02.xml", VARIANT).read()
print("D =", D, "м, fmin =", fmin, "Гц, fmax =", fmax, "Гц")

# считаем ЭПР
freq, lam, rcs = RaschetEPR(D, fmin, fmax).calculate()

Zapis().save("result.json", freq, lam, rcs)

print("\nПервые 20 строк result.json:")
with open("result.json") as f:
    for i, line in enumerate(f):
        if i == 20:
            break
        print(line.rstrip())

Grafik().show(freq, rcs)
print("\nГотово! Все засейвил.")