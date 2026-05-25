import re

def parse_lab(text):
    data = {}

    hb = re.search(r'Hb[:\s]+([\d\.]+)', text)
    wbc = re.search(r'WBC[:\s]+([\d\.]+)', text)

    data["Hb"] = float(hb.group(1)) if hb else None
    data["WBC"] = float(wbc.group(1)) if wbc else None

    return data 
