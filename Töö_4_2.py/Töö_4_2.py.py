import random

sonad = ["kaart", "kassi", "koera", "päike", "lilli", "metsa", "teras", "kooli", "pilve", "piima"]
salasona = sonad[random.randint(0, 9)]

proovitud = []
katse = 1

print("Salasõna: ----- (6 katset)")

while katse <= 6:
    print("Proovitud tähed:", proovitud)
    pakkumine = input("Sisesta sõna: ")

    # loeme tähed kokku
    pikkus = 0
    for taht in pakkumine:
        pikkus = pikkus + 1

    if pikkus == 5:
        for i in range(5):
            if pakkumine[i] not in proovitud:
                proovitud.append(pakkumine[i])

            if pakkumine[i] == salasona[i]:
                print(pakkumine[i], "- õiges kohas")
            elif pakkumine[i] in salasona:
                print(pakkumine[i], "- vales kohas")
            else:
                print(pakkumine[i], "- ei ole sõnas")

        if pakkumine == salasona:
            print("Õige sõna! Võitsid!")
            break

        katse = katse + 1
    else:
        print("Sõna peab olema 5 tähte pikk!")

if katse > 6:
    print("Katsed läbi! Õige sõna oli:", salasona)

