import numpy as np

def generate_correlated_matrix(n=100, p=5, seed=42):
    """Генерирует матрицу (n, p) с коррелированными признаками, используя метод разложения Холецкого."""
    np.random.seed(seed)
    # Случайная симметричная матрица
    A = np.random.randn(p, p)
    cov = A.T @ A   # теперь cov положительно полуопределена
    # Добавляем небольшой диагональный шум для улучшения обусловленности
    cov += np.eye(p) * 0.1
    mean = np.zeros(p)
    return np.random.multivariate_normal(mean, cov, size=n)

def generate_random_walks(n_walks=10, steps=100, seed=42):
    np.random.seed(seed)
    steps_array = np.random.choice([-1, 1], size=(n_walks, steps))
    walks = np.cumsum(steps_array, axis=1)
    return walks

def generate_uniform_data(n=200, dim=2, seed=42):
    np.random.seed(seed)
    return np.random.uniform(-3, 3, size=(n, dim))
