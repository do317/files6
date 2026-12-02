import json
with open("65_scores.json", "r", encoding="utf-8") as f:
    top = json.load(f)

kopa = 0
vardi = {}
for ieraksts in top:
    kopa += ieraksts["punkti"]
    if not (ieraksts["vards"] in vardi):
        vardi[ieraksts["vards"]] = 0
    vardi[ieraksts["vards"]] += 1
print(vardi.items())

avg = kopa / len(top)
print(f"{avg:.1f} k: {kopa}")

statistika = {"Mežs": 15, "Ala": 8, "Pils": 3}
for vieta, skaits in statistika.items():
    stabins = "#" * skaits
    print(f"{vieta:10} {stabins}")