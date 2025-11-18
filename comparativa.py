import matplotlib.pyplot as plt

plt.plot(sol.t, I, label="No lineal (SIR)")
plt.plot(sol.t, I0 + S0*(1-np.exp(-alpha*sol.t)), label="Lineal S-I")
plt.legend()
plt.title("Comparación Lineal vs No Lineal")
plt.xlabel("Tiempo")
plt.ylabel("Infectados")
plt.grid()
plt.savefig("comparacion.png")
plt.clf()
