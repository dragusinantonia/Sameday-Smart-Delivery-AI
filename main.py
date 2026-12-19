import numpy as np

# 1. Date istorice: 10 rute de livrare Sameday (date ilustrative)
# Coloane: distanta (km), nr. colete pe ruta, vreme rea (0/1)
date = np.array([
    [12, 40, 0],
    [25, 55, 1],
    [8,  30, 0],
    [30, 70, 1],
    [15, 45, 0],
    [20, 60, 1],
    [10, 35, 0],
    [28, 65, 0],
    [18, 50, 1],
    [22, 58, 0],
], dtype=float)
y = np.array([10, 38, 5, 52, 14, 35, 8, 33, 27, 24], dtype=float)  # intarziere (minute)

n = len(y)
X = np.column_stack([np.ones(n), date])          # matricea de design

# 2. Algebra liniara: OLS
Xt = X.T
G = Xt @ X                                       # matricea Gram
detG = np.linalg.det(G)
print("Matricea Gram G = X^T X:\n", np.round(G, 2))
print(f"det(G) = {detG:,.2f}  -> {'inversabila' if abs(detG) > 1e-9 else 'singulara'}")
G_inv = np.linalg.inv(G)
beta = G_inv @ Xt @ y                            # beta = (X^T X)^-1 X^T y
print("\nCoeficienti OLS [b0, distanta, colete, vreme]:", np.round(beta, 4))

y_ols = X @ beta

# 3. Media mobila ponderata (WMA) pe ultimele 3 zile ale fiecarei rute
istoric = np.array([  # intarzieri in ultimele 3 zile (cea mai recenta ultima)
    [9, 11, 10], [35, 40, 37], [6, 4, 5], [48, 55, 50], [12, 15, 13],
    [30, 36, 34], [7, 9, 8], [30, 35, 32], [25, 28, 26], [20, 25, 23],
], dtype=float)
w = np.array([1, 2, 3]) / 6
y_wma = istoric @ w

# 4. Model hibrid
alpha = 0.7
y_hibrid = alpha * y_ols + (1 - alpha) * y_wma

def metrici(real, pred):
    e = real - pred
    mae = np.mean(np.abs(e))
    rmse = np.sqrt(np.mean(e**2))
    r2 = 1 - np.sum(e**2) / np.sum((real - real.mean())**2)
    return mae, rmse, r2

print("\nModel   |   MAE  |  RMSE  |   R^2")
for nume, p in [("OLS", y_ols), ("WMA", y_wma), ("Hibrid", y_hibrid)]:
    mae, rmse, r2 = metrici(y, p)
    print(f"{nume:7s} | {mae:6.2f} | {rmse:6.2f} | {r2:6.3f}")

# 5. Predictie pentru o ruta noua
ruta_noua = np.array([1, 26, 62, 1])
pred = ruta_noua @ beta
print(f"\nRuta noua (26 km, 62 colete, vreme rea): intarziere estimata = {pred:.1f} min")

# 6. Timp tampon (analog stocului de siguranta): TB = z * sigma
z = 1.65                                          # nivel de serviciu 95%
sigma = np.std(y - y_hibrid, ddof=1)
TB = z * sigma
print(f"Timp tampon recomandat (95%): {TB:.1f} min -> fereastra comunicata clientului: +{pred + TB:.0f} min")

# 7. Optimizare: marimea optima a lotului de reaprovizionare easybox (tip EOQ)
# C(Q) = (D/Q)*S + (Q/2)*H ; C'(Q) = 0 => Q* = sqrt(2DS/H)
D = 12000   # colete / luna intr-o zona
S = 150     # cost fix per cursa (lei)
H = 0.5     # cost de "stocare"/asteptare per colet (lei/luna)
Q = np.sqrt(2 * D * S / H)
C = (D / Q) * S + (Q / 2) * H
print(f"\nLot optim per cursa Q* = {Q:.0f} colete, curse/luna = {D/Q:.1f}, cost minim = {C:.2f} lei")
print(f"Verificare: C''(Q*) = {2*D*S/Q**3:.6f} > 0 -> minim")
