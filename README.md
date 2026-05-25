## 📄 Финальный `README.md` для `numpy_analysis_project`

```markdown
# NumPy Analysis Project (интерактивная визуализация с Plotly)

**Портфолио-проект для Data Engineer / Data Analyst**  
Генерация многомерных данных, статистический анализ, случайные блуждания, линейная алгебра (собственные значения, SVD) и **интерактивные графики** на Plotly.

## 🚀 Быстрый старт

### Локально (Python 3.9+)

```bash
pip install -r requirements.txt
python main.py
```

### Docker (рекомендуется)

```bash
docker build -t numpy_analysis .
docker run --rm -v ${PWD}/data:/app/data numpy_analysis
```

После выполнения в папке `data/processed` появятся CSV и HTML‑файлы.  
Интерактивные графики откройте в любом браузере.

## 📊 Что делает проект

1. **Генерация коррелированных данных** (500 строк, 5 признаков) – метод Холецкого, сохранение в `data/raw/X_matrix.npy`.
2. **Статистика**: средние вектора, корреляционная матрица (CSV, интерактивная тепловая карта).
3. **Случайные блуждания**: 20 траекторий по 200 шагов (`data/raw/random_walks.npy`), расчёт макс. смещения и финальной позиции.
4. **Линейная алгебра**: собственные значения корреляционной матрицы (`eigenvalues.csv`), сингулярные числа SVD.
5. **Интерактивная визуализация** (Plotly):
   - Тепловая карта корреляционной матрицы
   - Траектории случайных блужданий
   - Гистограмма распределения первого признака
   - График сингулярных чисел

## 📂 Структура

```
numpy_analysis_project/
├── data/
│   ├── raw/              # сырые данные (X_matrix.npy, random_walks.npy)
│   └── processed/        # результаты (CSV, HTML)
├── src/                  # модули: generate, stats, random_walk, la, visualize, utils
├── tests/                # юнит‑тесты (pytest)
├── main.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## 🛠 Технологии

- **NumPy** – все вычисления (векторизация, линейная алгебра)
- **Plotly** – интерактивные HTML‑графики
- **pytest** – тестирование
- **Docker** – воспроизводимое окружение

## 🧪 Запуск тестов

```bash
pytest tests/ -v
```

## 📈 Пример вывода (логи)

```
2026-05-25 19:20:59,584 - INFO - Starting NumPy analysis project
2026-05-25 19:20:59,617 - INFO - Generated correlated data shape: (500, 5)
2026-05-25 19:20:59,618 - INFO - Saved raw data to data/raw/X_matrix.npy
2026-05-25 19:20:59,619 - INFO - Sample mean: [-0.0405 -0.0422  0.0461 -0.1432 -0.0849]
2026-05-25 19:21:00,034 - INFO - Max displacement stats: mean=17.35, std=6.77
2026-05-25 19:21:00,034 - INFO - Final position stats: mean=0.70, std=12.70
2026-05-25 19:21:00,038 - INFO - Top 3 eigenvalues: [2.01 1.24 0.96]
2026-05-25 19:21:00,040 - INFO - Singular values (first 5): [79.25 50.98 37.62 28.18 8.68]
```

## 👤 Автор

[Dmitriy Kabanov](https://github.com/DmitriyKabanov-AI)
```

### Как применить

Скопируйте этот текст и сохраните в файл `README.md` в корне проекта `numpy_analysis_project` (замените существующий пустой файл). После этого можно коммитить и пушить на GitHub.