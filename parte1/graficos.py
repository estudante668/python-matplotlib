from sklearn.datasets import make_regression
import matplotlib.pyplot as plt

# Gerar dados sintéticos
x, y = make_regression(n_samples=200, n_features=1, noise=30)

# Criar gráfico de dispersão
plt.scatter(x, y, color='blue', alpha=0.6)
plt.title("Dispersão dos dados gerados")
plt.xlabel("Variável independente (x)")
plt.ylabel("Variável dependente (y)")

print("Script executado com sucesso!")

# Exibir gráfico
plt.show()