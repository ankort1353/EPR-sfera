import json


class Zapis:

    def save(self, filename, freq, lam, rcs):
        data = {
            "freq": freq.tolist(),
            "lambda": lam.tolist(),
            "rcs": rcs.tolist(),
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
