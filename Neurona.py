import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def neurona_paraguas(x1, x2, w1, w2, bias):
    z = (x1 * w1) + (x2 * w2) + bias
    salida = sigmoid(z)
    return salida

print("Decidamos si llevar paraguas ☔")
#pronóstico de lluvia
x1 = float(input("¿El pronóstico dice que va a llover? (0 = no, 1 = sí): "))
#estado del cielo
x2 = float(input("¿Qué tan nublado está el cielo? (0 = despejado, 1 = muy nublado): "))

w1 = 0.9   
w2 = 0.5   
bias = -0.4 

resultado = neurona_paraguas(x1, x2, w1, w2, bias)

print("\nProbabilidad de llevar paraguas:", round(resultado, 3))
if resultado > 0.5:
    print("➡ Decisión: Llevar paraguas ☔")
else:
    print("➡ Decisión: No llevar paraguas 😎")