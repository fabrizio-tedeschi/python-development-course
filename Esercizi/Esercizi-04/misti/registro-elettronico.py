def voti_massimi(studenti):
    print("Voti massimi studenti:")
    for stud in studenti:
        print(stud["nome"], max(stud["voti"]))

def medie_studenti(studenti):
    print("Medie studenti:")
    for stud in studenti:
        voti = stud["voti"]
        media = sum(voti)/len(voti)
        print(stud["nome"], round(media, 2))

def voti_suff(studenti):
    for stud in studenti:
        suff = 0
        voti = stud["voti"]
        for v in voti:
            if v >= 6:
                suff += 1   
        print(stud["nome"], suff, "voti sufficienti") 

studenti = [
    {"nome": "Anna", "voti": [8, 7, 9]},
    {"nome": "Luca", "voti": [5, 6, 4]},
    {"nome": "Sara", "voti": [10, 9, 9]},
]

voti_massimi(studenti)
print()
medie_studenti(studenti)
print()
voti_suff(studenti)