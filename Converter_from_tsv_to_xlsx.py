import pandas as pd

# 1. Читання TSV-файлу
# Використовуємо pd.read_csv, але вказуємо sep='\t' (символ табуляції)
file_name = 'товари_2025-11-13'

try:
    df = pd.read_csv(f'new_folder/{file_name}.tsv', sep='\t')
    print(f"Йде обробка...зачекайте")
    # 2. Запис у XLSX-файл
    # Використовуємо метод to_excel
    # index=False виключає запис індексів рядків Pandas в Excel-файл
    df.to_excel(f'new_folder/{file_name}.xlsx', index=False)

    print(f"Успішно конвертовано! Файл збережено як : {file_name}.xlsx")

except FileNotFoundError:
    print("Помилка: Файл 'ваш_файл.tsv' не знайдено.")
except Exception as e:
    print(f"Виникла помилка під час обробки: {e}")

