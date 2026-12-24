import matplotlib.pyplot as plt


class Grafik:

    def show(self, freq, rcs, filename="rcs.png"):
        plt.plot(freq / 1e9, rcs)  # частота ГГц, масштаб лин-ый
        plt.xlabel("Частота, ГГц")
        plt.ylabel("ЭПР, м^2")
        plt.title #ЭПР ипс
        plt.grid(True)
        plt.savefig(filename)
        plt.show()
