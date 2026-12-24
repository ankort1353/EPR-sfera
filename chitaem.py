import xml.etree.ElementTree as ET


class Chitaem:
    # чтение XML
    def __init__(self, filename, variant):
        self.filename = filename
        self.variant = variant

    def read(self):
        with open(self.filename, encoding="utf-8") as f:
            text = f.read()
        # меняем вер XML
        text = text.replace('version="1.1"', 'version="1.0"')
        root = ET.fromstring(text)

        # ищем вар
        for v in root.findall("variant"):
            if int(v.get("number")) == self.variant:
                D = float(v.find("D").text)
                fmin = float(v.find("fmin").text)
                fmax = float(v.find("fmax").text)
                return D, fmin, fmax