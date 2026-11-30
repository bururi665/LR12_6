"""Намеренно плохой код (исходник для рефакторинга): прогноз выручки по воронке сделок."""
def calc(d, m=None):
    # плохо: магические числа, дублирование, нет проверок, непонятные имена, кортеж вместо структуры
    t = 0
    c = {}
    mg = {}
    for i in d:
        if m != None and i.get("manager") != m:  # noqa: E711 — плохой код оставлен как есть
            continue
        v = 0
        if i["stage"] == "won":
            v = i["amount"]
            if i["amount"] > 1000000:
                v = v - i["amount"] * 0.05
        elif i["stage"] == "negotiation":
            v = i["amount"] * 0.8 * i["probability"] / 100
            if i["amount"] > 1000000:
                v = v - i["amount"] * 0.8 * i["probability"] / 100 * 0.05
        elif i["stage"] == "proposal":
            v = i["amount"] * 0.6 * i["probability"] / 100
            if i["amount"] > 1000000:
                v = v - i["amount"] * 0.6 * i["probability"] / 100 * 0.05
        else:
            pass
        t = t + v
        if i["stage"] in c:
            c[i["stage"]] = c[i["stage"]] + 1
        else:
            c[i["stage"]] = 1
        if v > 0:
            k = i.get("manager", "-")
            if k in mg:
                mg[k] = mg[k] + v
            else:
                mg[k] = v
    return t, c, mg
