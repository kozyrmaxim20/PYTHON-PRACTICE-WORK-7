#1
table = [
    ['folder', 'coursework.doc', 'folder', 'pict.png', 'data.accdb'],
    ['icon.ico', 'script.js', 'index.html', 'style.css', 'prog.py'],
    ['my_song.mp3', 'anapa-2003.jpg', 'cs_1.6.exe', 'folder', 'cheat.txt'],
    ['notes.txt', 'main.py', 'work.pdf', 'cartoon.mp4', 'array.py'],
    ['project.psd', 'cycle.py', 'folder', 'cycle.js', 'turtle.py']
]

print("Начальный список")
for row in table:
    print(row)

table_no_folders = []
for row in table:
    new_row = []
    for item in row:
        if item == 'folder':
            continue
        elif item == 'data.accdb':
            new_row.append('data.sql')
        else:
            new_row.append(item)
    table_no_folders.append(new_row)

print("Без папок и с заменой data")
for row in table_no_folders:
    print(row)

print("Все файлы .py:")
py_files = []
for row in table:
    for item in row:
        if item.endswith('.py'):
            py_files.append(item)

print(' '.join(py_files))

print("Все new_файлы.js:")
js_files = []
for row in table:
    for item in row:
        if item.endswith('.js'):
            js_files.append('new_' + item)

print(' '.join(js_files))

#2

word_numb = ["ноль", "один", "два", "три", "четыре", "пять",
             "шесть", "семь", "восемь", "девять"]

try:
    n = int(input("Введите число от 0 до 9: "))
    if 0 <= n <= 9:
        for i in range(n + 1):
            print(word_numb[i])
    else:
        print("Введите число <= 9")
except ValueError:
    print("Ошибка: нужно ввести целое число")

#3

bin_sy = ['11011111', '11011101', '11000111', '11011100', '11011110']

decimal_numbers = []
for binary in bin_sy:
    decimal = int(binary, 2)
    decimal_numbers.append(decimal)
    print(f"{binary} (двоичное) = {decimal} (десятичное)")

print(f"\nМаксимальное число: {max(decimal_numbers)}")
print(f"Минимальное число: {min(decimal_numbers)}")

#4
matrix = [
    [1, 2, 3],
    [4, "слово", 6],
    [7, 8, 9]
]

print("Исходная матрица:")
for row in matrix:
    print(row)

for i, row in enumerate(matrix):
    for j, element in enumerate(row):
        if isinstance(element, str):
            matrix[i][j] = len(element)

print("\nМатрица после замены строк на их длину:")
for row in matrix:
    print(row)

total_sum = sum(sum(row) for row in matrix)
print(f"\nСумма всех элементов матрицы: {total_sum}")

#5

matrix_3x3 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Матрица 3x3:")
for row in matrix_3x3:
    print(row)

diagonal_sum = 0
for i in range(len(matrix_3x3)):
    diagonal_sum += matrix_3x3[i][i]

print(f"\nСумма элементов по диагонали слева направо: {diagonal_sum}")

diagonal_sum_right_left = 0
n = len(matrix_3x3)
for i in range(n):
    diagonal_sum_right_left += matrix_3x3[i][n - 1 - i]

print(f"Сумма элементов по диагонали справа налево: {diagonal_sum_right_left}")