import numpy as np
import matplotlib.pyplot as plt
from maze_env import make_maze, plot_maze
import time

from doolhofje   import way_out as idee_1
from doolhofje_2 import way_out as idee_2


def model(n, a, c):
    return c * (n ** a)


amount = 15

n_values = []
time_values_1 = []
time_values_2 = []

for n in np.array(range(2 * amount)) * 2 + 7:
    n_duur_1 = []
    n_duur_2 = []

    for i in range(100):
        maze, start = make_maze(n, None)

        time_start = time.perf_counter()
        idee_1(maze, start)
        time_end = time.perf_counter()
        n_duur_1.append(time_end - time_start)

        time_start = time.perf_counter()
        idee_2(maze, start)
        time_end = time.perf_counter()
        n_duur_2.append(time_end - time_start)

    duur_1 = np.mean(n_duur_1)
    duur_2 = np.mean(n_duur_2)

    print(n, ' van de ', amount*4+7)
    n_values.append(n)
    time_values_1.append(duur_1)
    time_values_2.append(duur_2)

print(n_values)
print(time_values_1)
print(time_values_2)

fig, assen = plt.subplots(1, 3, figsize=(15, 4))

for tijden, naam in [(time_values_1, "idee 1"), (time_values_2, "idee 2")]:
    assen[0].plot(n_values, tijden, "o", label=naam)
    assen[1].semilogy(n_values, tijden, "o", label=naam)
    assen[2].loglog(n_values, tijden, "o", label=naam)

for ax in assen:
    ax.set_xlabel("Maze grootte n")
    ax.set_ylabel("Gemiddelde tijd (seconden)")
    ax.grid(True)
    ax.legend()

assen[0].set_title("Gewone schaal")
assen[1].set_title("Logaritmische tijdas")
assen[2].set_title("Logaritmische assen")

plt.tight_layout()
plt.show()

a_1, log_c_1 = np.polyfit(np.log(n_values), np.log(time_values_1), 1)
c_1 = np.exp(log_c_1)
print(f"idee 1: tijd ≈ {c_1:.4g} * n^{a_1:.2f}")

a_2, log_c_2 = np.polyfit(np.log(n_values), np.log(time_values_2), 1)
c_2 = np.exp(log_c_2)
print(f"idee 2: tijd ≈ {c_2:.4g} * n^{a_2:.2f}")


# Nieuw plotje met de meetpunten en de modellen
plt.figure()

plt.plot(n_values, time_values_1, "ok", label="idee 1 metingen")
plt.plot(n_values, time_values_2, "or", label="idee 2 metingen")

plt.plot(n_values, model(np.array(n_values), a_1, c_1), "-k", label="idee 1 model")
plt.plot(n_values, model(np.array(n_values), a_2, c_2), "-r", label="idee 2 model")

plt.grid(True)
plt.xlabel("n waardes")
plt.ylabel("tijd waardes (seconden)")
plt.legend()
plt.show()

print('idee 1 tijd met n = 1.000.000 = ', model(1000000, a_1, c_1),
      ' s ', ' = ',model(1000000, a_1, c_1)/86400, ' dagen ')
print('idee 2 tijd met n = 1.000.000 = ', model(1000000, a_2, c_2),
      ' s ', ' = ',model(1000000, a_2, c_2)/86400, ' dagen ')