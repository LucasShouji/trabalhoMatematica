import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

# Definir a variável simbólica
t = sp.symbols('t')

# Definir a função posição s(t)
# Exemplo: s(t) = t**3 - 6*t**2 + 9*t + 2
s = t**3 - 6*t**2 + 9*t + 2

# Calcular derivadas: velocidade v(t) e aceleração a(t)
v = sp.diff(s, t)
a = sp.diff(v, t)

print(f"Função posição s(t): {s}")
print(f"Função velocidade v(t) = s'(t): {v}")
print(f"Função aceleração a(t) = v'(t): {a}")

# Converte funções simbólicas em funções numéricas para ser desenhado o gráfico
s_func = sp.lambdify(t, s, 'numpy')
v_func = sp.lambdify(t, v, 'numpy')
a_func = sp.lambdify(t, a, 'numpy')

# Gerar valores de t para gerar o desenho
t_vals = np.linspace(0, 10, 400)

# Avaliar as funções nos valores de t
s_vals = s_func(t_vals)
v_vals = v_func(t_vals)
a_vals = a_func(t_vals)

# Garante a geração de constantes e funções lineares, quadráticas, etc.
if np.isscalar(s_vals):
    s_vals = np.full_like(t_vals, s_vals)
if np.isscalar(v_vals):
    v_vals = np.full_like(t_vals, v_vals)
if np.isscalar(a_vals):
    a_vals = np.full_like(t_vals, a_vals)

# Gerar gráfico
plt.figure(figsize=(10, 6))
plt.plot(t_vals, s_vals, label='Posição s(t)', color='blue')
plt.plot(t_vals, v_vals, label='Velocidade v(t)', color='green')
plt.plot(t_vals, a_vals, label='Aceleração a(t)', color='red')

plt.title('Movimento: Posição, Velocidade e Aceleração')
plt.xlabel('Tempo (t)')
plt.ylabel('Valor')
plt.legend()
plt.grid(True)
plt.show()