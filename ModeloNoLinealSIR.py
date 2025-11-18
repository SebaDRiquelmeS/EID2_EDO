import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Parámetros
alpha = 0.002
beta = 0.3
S0, I0, R0 = 999, 1, 0

def sir_no_lineal(t, y):
    S, I, R = y
    dS = -alpha * S * I
    dI = alpha * S * I - beta * I
    dR = beta * I
    return [dS, dI, dR]

t_eval = np.linspace(0, 40, 500)
sol = solve_ivp(sir_no_lineal, (0, 40), [S0, I0, R0], t_eval=t_eval)

S, I, R = sol.y

plt.plot(sol.t, S)
plt.title("S(t) - Modelo SIR No Lineal")
plt.xlabel("Tiempo")
plt.ylabel("Susceptibles")
plt.grid()
plt.savefig("S_nolineal.png")
plt.clf()

plt.plot(sol.t, I)
plt.title("I(t) - Modelo SIR No Lineal")
plt.xlabel("Tiempo")
plt.ylabel("Infectados")
plt.grid()
plt.savefig("I_nolineal.png")
plt.clf()

plt.plot(sol.t, R)
plt.title("R(t) - Modelo SIR No Lineal")
plt.xlabel("Tiempo")
plt.ylabel("Recuperados")
plt.grid()
plt.savefig("R_nolineal.png")
plt.clf()
