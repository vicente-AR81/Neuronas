import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def neurona_cruzar(x1, x2, w1, w2, bias):
    z = (x1 * w1) + (x2 * w2) + bias
    salida = sigmoid(z)
    return salida

print("¿Decidimos si cruzar la calle? 🚦")

x1 = float(input("Luz del semáforo (0 = rojo, 1 = verde): "))
x2 = float(input("Nivel de tráfico (0 = mucho, 1 = nada): "))

w1 = 0.5   # Importancia de la luz del semáforo
w2 = 1.2   # Importancia del tráfico
bias = -0.8

resultado = neurona_cruzar(x1, x2, w1, w2, bias)

print("\nProbabilidad de cruzar:", round(resultado, 3))

if resultado > 0.5:
    print("➡ Decisión: Cruzar la calle 🚶‍♂️")
else:
    print("➡ Decisión: No cruzar 🚫")
