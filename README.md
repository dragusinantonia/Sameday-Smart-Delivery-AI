# Sameday Smart Delivery AI

**Utilizarea inteligenței artificiale pentru anticiparea întârzierilor și optimizarea livrărilor la Sameday, prin metode de algebră liniară, analiză matematică și statistică**

* **Universitate:** Academia de Studii Economice din București (ASE)
* **Facultate:** Cibernetică, Statistică și Informatică Economică (CSIE)
* **Disciplina:** Matematică (Anul I)
* **Student:** [Numele tău]
* **Profesor coordonator:** [Numele profesorului]

---

## Descrierea proiectului

Depozitul conține implementarea în Python a unui model matematic care estimează întârzierea livrărilor pe rutele de curierat (studiu de caz: **Sameday**). Pe baza estimării, modelul calculează un timp-tampon pentru fereastra de livrare comunicată clientului și dimensiunea optimă a loturilor de colete pe cursă (de exemplu, pentru reaprovizionarea lockerelor easybox).

Problema: întârzierile depind de distanță, de volumul de colete și de vreme. Dacă nu sunt anticipate, clienții sunt nemulțumiți și costurile operaționale cresc.

### Variabile

* `x1`: distanța rutei (km)
* `x2`: numărul de colete pe rută
* `x3`: vreme nefavorabilă (0 = nu, 1 = da)
* `y`: întârzierea (minute)

### Metode matematice utilizate

* **Algebră liniară:** reprezentare matriceală, transpusă, matricea Gram ($G = X^T X$), determinant ($\det(G) = 942\,276 \neq 0$, deci G e inversabilă), inversă și rezolvarea sistemului normal $\beta = (X^TX)^{-1}X^Ty$ prin Metoda celor mai mici pătrate (OLS).
* **Statistică și modelare hibridă:** media mobilă ponderată (WMA, ponderi 1/6, 2/6, 3/6) pentru istoricul recent al fiecărei rute, combinarea scorurilor cu $\alpha = 0{,}7$ și validarea prin MAE, RMSE și $R^2$.
* **Analiză matematică și optimizare:** timp-tampon $TB = z \cdot \sigma$ (nivel de serviciu 95%, $z = 1{,}65$) și lotul optim pe cursă, obținut prin minimizarea funcției de cost $C(Q) = \frac{D}{Q}S + \frac{Q}{2}H$, cu $Q^* = \sqrt{2DS/H}$ și $C''(Q^*) > 0$.

---

## Rezultate

**Model de regresie:**
$\hat{y} = -12{,}84 + 1{,}10 \cdot x_1 + 0{,}24 \cdot x_2 + 10{,}94 \cdot x_3$

Fiecare km în plus adaugă aproximativ 1,1 minute de întârziere, iar vremea rea adaugă aproximativ 11 minute.

| Model  | MAE  | RMSE | R²    |
|--------|------|------|-------|
| OLS    | 1,43 | 1,83 | 0,984 |
| WMA    | 0,47 | 0,54 | 0,999 |
| Hibrid | 0,98 | 1,28 | 0,992 |

* Rută nouă (26 km, 62 colete, vreme rea): întârziere estimată **41,8 min**
* Timp-tampon (95%): **2,2 min**, deci fereastra comunicată clientului este de +44 min
* Lot optim: **Q\* ≈ 2683 colete/cursă**, aproximativ 4,5 curse/lună, cost minim 1341,64 lei

*Datele sunt ilustrative, construite pentru demonstrarea metodei, nu date reale Sameday.*

---

## Cum se rulează codul

1. Instalează biblioteca necesară:
```shell
pip install -r requirements.txt
```
2. Rulează:
```shell
python main.py
```
