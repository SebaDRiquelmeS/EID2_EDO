import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Parámetros
alpha = 0.002
beta = 0.3
S0, I0, R0 = 999, 1, 0

def modelo_lineal_sir(t, y):
    S, I, R = y
    dS = -alpha * S
    dI = alpha * S - beta * I
    dR = beta * I
    return [dS, dI, dR]

t_eval = np.linspace(0, 40, 500)
sol = solve_ivp(modelo_lineal_sir, (0, 40), [S0, I0, R0], t_eval=t_eval)

S, I, R = sol.y

plt.plot(sol.t, S)
plt.title("Modelo Lineal S(t)")
plt.xlabel("Tiempo")
plt.ylabel("Susceptibles")
plt.grid()
plt.savefig("lineal_sir_S.png")
plt.clf()

plt.plot(sol.t, I)
plt.title("Modelo Lineal I(t)")
plt.xlabel("Tiempo")
plt.ylabel("Infectados")
plt.grid()
plt.savefig("lineal_sir_I.png")
plt.clf()

plt.plot(sol.t, R)
plt.title("Modelo Lineal R(t)")
plt.xlabel("Tiempo")
plt.ylabel("Recuperados")
plt.grid()
plt.savefig("lineal_sir_R.png")
plt.clf()
