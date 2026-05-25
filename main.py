import numpy as np
from src.generate import generate_correlated_matrix, generate_random_walks
from src.stats import sample_mean, correlation_matrix
from src.random_walk import max_displacement, final_position
from src.la import eigenvalues_sorted, svd_analysis
from src.visualize import plot_histogram, plot_random_walks, plot_correlation_matrix, plot_singular_values
from src.utils import setup_logger

logger = setup_logger()

def main():
    logger.info("Starting NumPy analysis project (plotly version)")

    # 1. Генерация коррелированных данных
    X = generate_correlated_matrix(n=500, p=5)
    logger.info(f"Generated correlated data shape: {X.shape}")
    # Сохраняем исходные данные в data/raw
    np.save("data/raw/X_matrix.npy", X)
    logger.info("Saved raw data to data/raw/X_matrix.npy")

    # 2. Статистика
    mean_vec = sample_mean(X)
    logger.info(f"Sample mean: {mean_vec}")
    corr = correlation_matrix(X)
    # Сохраняем корреляционную матрицу (обработанные данные)
    np.savetxt("data/processed/correlation_matrix.csv", corr, delimiter=",",
               header=",".join([f"f{i}" for i in range(corr.shape[0])]), comments="")
    plot_correlation_matrix(corr, save_path="data/processed/correlation_matrix.html")

    # 3. Случайные блуждания
    walks = generate_random_walks(n_walks=20, steps=200)
    np.save("data/raw/random_walks.npy", walks)  # сохраняем исходные блуждания
    logger.info("Saved raw walks to data/raw/random_walks.npy")
    plot_random_walks(walks, save_path="data/processed/random_walks.html")
    max_disp = max_displacement(walks)
    final_pos = final_position(walks)
    logger.info(f"Max displacement stats: mean={max_disp.mean():.2f}, std={max_disp.std():.2f}")
    logger.info(f"Final position stats: mean={final_pos.mean():.2f}, std={final_pos.std():.2f}")

    # 4. Линейная алгебра
    eigvals = eigenvalues_sorted(corr)
    logger.info(f"Top 3 eigenvalues of correlation matrix: {eigvals[:3]}")
    np.savetxt("data/processed/eigenvalues.csv", eigvals, delimiter=",")
    s_vals = svd_analysis(X)
    logger.info(f"Singular values (first 5): {s_vals[:5]}")
    plot_singular_values(s_vals, save_path="data/processed/singular_values.html")

    # 5. Дополнительная гистограмма
    plot_histogram(X[:, 0], title="Distribution of first feature", bins=30,
                   save_path="data/processed/feature_histogram.html")

    logger.info("All results and interactive plots saved to data/processed/")
    logger.info("Raw data saved to data/raw/")
    logger.info("Open .html files in browser to explore interactive visualizations.")
    logger.info("NumPy analysis pipeline finished successfully")

if __name__ == '__main__':
    main()
