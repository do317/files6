
import json
import random
import csv

def ielade_jautajumus():
    with open("66_jautajumi.json", "r", encoding="utf-8") as fails:
        return json.load(fails)

def spele_quiz(jautajumi, vards):
    punkti = 0
    for k in random.sample(jautajumi, 5):
        print(k["teksts"]," varianti: ", k["varianti"])
        if input() == k["varianti"][k["pareizais"]]:
            punkti+=1
            print("Pareizi")
        else:
            print("Nepareizi")

    with open("66_highscore.csv", "a", encoding="utf-8") as fails:
        fails.write(f"{vards},{punkti}\n")

def paradi_top():
    with open("66_highscore.csv", "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        top = []
        for _, r in enumerate(reader, start=1):
            top.append((r[0].strip(), int(r[1].strip())))
        top.sort(key=lambda x: x[1], reverse=True)
        for ieraksts in top[:5]:
            print(ieraksts[0],": ",ieraksts[1])


paradi_top()

spele_quiz(ielade_jautajumus(),input("Vārds: "))
paradi_top()