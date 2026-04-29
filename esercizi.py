# ==========================================================
# ESERCIZI PYTHON
# ==========================================================

# ----------------------------------------------------------
# 1. Lista di liste
# ----------------------------------------------------------
mat = [
    [0, 1, 2, 3, 4],
    [5, 6, 7, 8, 9],
    [10, 11, 12, 13, 14]
]

print("Esercizio 1")
print("Può rappresentare una tabella o matrice.")
print("Elemento riga 2 colonna 3:", mat[1][2])   # valore 7
print()

# ----------------------------------------------------------
# 2. Modulo math
# ----------------------------------------------------------
import math

print("Esercizio 2")
print("sin(pi):", math.sin(math.pi))
print("cos(pi):", math.cos(math.pi))
print("factorial(5):", math.factorial(5))
print("pi:", math.pi)
print()

# ----------------------------------------------------------
# 3. degrees(pi)
# ----------------------------------------------------------
print("Esercizio 3")
print("math.degrees(math.pi):", math.degrees(math.pi))
print("Significa conversione da radianti a gradi.")
print()

# ----------------------------------------------------------
# 4. Pandas vendite
# ----------------------------------------------------------
import pandas as pd

vendite = [2000, 5500, 7200, 4320, 1280, 1900, 2500, 3900, 6410, 8150, 7100, 5350]
vendite = pd.Series(vendite)

print("Esercizio 4")
print("Massima:", vendite.max())
print("Minima:", vendite.min())
print("Maggiori di 5000:")
print(vendite[vendite > 5000])
print("Quante:", len(vendite[vendite > 5000]))
print("Minori di 3000:")
print(vendite[vendite < 3000])
print("Media:", vendite.mean())
print()

# ----------------------------------------------------------
# 5. Dizionario e Series
# ----------------------------------------------------------
fatturati_dict = {
    1997: 12000, 1998: 15000, 1999: 20000, 2000: 23000,
    2001: 25000, 2002: 17000, 2003: 14000, 2004: 21000
}

fatturati_series = pd.Series(
    [12000, 15000, 20000, 23000, 25000, 17000, 14000, 21000],
    index=range(1997, 2005)
)

print("Esercizio 5")
print("Dict 1997:", fatturati_dict[1997])
print("Series 1997:", fatturati_series[1997])
print("La Series permette media, max, filtri, grafici...")
print("Media Series:", fatturati_series.mean())
print()

# ----------------------------------------------------------
# 6. Raddoppiare stipendi
# ----------------------------------------------------------
stipendi = pd.Series([100,200,300,400,500,600,700,800,900,1000])

print("Esercizio 6")

# con for
nuovi_stipendi = []
for s in stipendi:
    nuovi_stipendi.append(s * 2)
print("Con for:", nuovi_stipendi)

# con masking / operazione vettoriale
print("Con masking:", stipendi * 2)
print()

# ----------------------------------------------------------
# 7. Tre numeri più grandi
# ----------------------------------------------------------
numeri = [8, 3, 10, 10, 2]

print("Esercizio 7")
if len(numeri) < 3:
    print("Lista troppo corta")
else:
    ordinati = sorted(numeri, reverse=True)
    print("Tre più grandi:", ordinati[:3])
print()

# ----------------------------------------------------------
# 8. Media numeri >= K
# ----------------------------------------------------------
lista = [5, 8, 10, 2, 7]
K = 7

print("Esercizio 8")
filtrati = [x for x in lista if x >= K]

if len(filtrati) > 0:
    media = sum(filtrati) / len(filtrati)
    print("Media:", media)
else:
    print("Nessun numero trovato")
print()

# ----------------------------------------------------------
# 9. Asterischi
# ----------------------------------------------------------
numeri = [5, 2, 3, 4]

print("Esercizio 9")
for n in numeri:
    print("*" * n)
print()

# ----------------------------------------------------------
# 10. Codici fiscali
# ----------------------------------------------------------
lista_cf = [
    "ABCDEF95G01A123B",
    "GHIJKL91M02A321C",
    "MNOPQR89S03A456D",
    "STUVWX95Z04A654E",
    "XYZABC01D05A789F",
    "DEFGHI95J06A987G"
]

print("Esercizio 10")
lista_95 = []

for cf in lista_cf:
    if "95" in cf:
        lista_95.append(cf)
        cognome = cf[:3]
        nome = cf[3:6]
        print(cf, "- Cognome:", cognome, "- Nome:", nome)

print("Lista con 95:", lista_95)
print()

# ----------------------------------------------------------
# 11. Studenti prima edizione
# ----------------------------------------------------------
studenti = ["Alex", "Bob", "Cindy", "Dan", "Emma", "Faith", "Grace", "Henry"]
corsi = ["Cybersecurity", "Data Analyst", "Backend", "Frontend",
         "Data Analyst", "Backend", "Frontend", "Cybersecurity"]
edizioni = [1,2,3,2,2,1,3,3]

print("Esercizio 11")
for i in range(len(studenti)):
    if edizioni[i] == 1:
        print(studenti[i])
print()

# ----------------------------------------------------------
# 12. Euro in Dollaro
# ----------------------------------------------------------
prezzi = ["100 €", "200 €", "500 €", "10 €", "50 €", "70 €"]

print("Esercizio 12")
nuovi_prezzi = []

for p in prezzi:
    nuovi_prezzi.append(p.replace("€", "$"))

print(nuovi_prezzi)
print()

# ----------------------------------------------------------
# 13. Due squadre
# ----------------------------------------------------------
studenti = ["Alex", "Bob", "Cindy", "Dan", "Emma",
            "Faith", "Grace", "Henry", "Isabelle", "John"]

print("Esercizio 13")
squadra1 = []
squadra2 = []

for i in range(len(studenti)):
    if i % 2 == 0:
        squadra1.append(studenti[i])
    else:
        squadra2.append(studenti[i])

print("Squadra 1:", squadra1)
print("Squadra 2:", squadra2)
print()

# ----------------------------------------------------------
# 14. Guadagni e media precedenti
# ----------------------------------------------------------
guadagni = [100, 90, 70, 40, 50, 80, 90, 120, 80, 20, 50, 50]

print("Esercizio 14")

for i in range(len(guadagni)):
    if i == 0:
        print("Mese 1:", guadagni[i], "€")
    else:
        media_prec = sum(guadagni[:i]) / i

        if guadagni[i] > media_prec:
            confronto = "maggiore"
        else:
            confronto = "minore"

        print("Mese", i+1, ":", guadagni[i], "€",
              "(media prec:", round(media_prec,2),
              "- guadagno", confronto + ")")
