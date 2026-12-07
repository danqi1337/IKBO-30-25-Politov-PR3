# Практическая работа №3 — вариант 21

Ассемблер и интерпретатор учебной виртуальной машины.

## Язык

YAML-список команд: `[load, B, C]`, `[read, B, C]`,
`[write, B, C]`, `[xor, B, C, D]`. Операнды — целые без знака.

## Семантика

- load: M[C] = B.
- read: M[C] = M[M[B]].
- write: M[M[B]] = M[C].
- xor: M[B] = M[C] ^ M[D].

Коды операций: 0, 5, 1, 2; размеры: 6, 8, 8, 12 байт.
Поля упакованы от младших битов, порядок байтов little-endian.
Память данных разреженная, начальные значения равны нулю.
Память команд отделена. Выполнение заканчивается в конце файла.

## Запуск (Python 3.10+)

```bat
python -m pip install -r requirements.txt
python src/assembler.py -i examples/spec.yaml -o spec.bin --test
python src/assembler.py -i examples/vector1.yaml -o vector.bin
python src/interpreter.py -i vector.bin -o dump.csv --start 100 --end 106
set PYTHONPATH=src
python -m unittest discover -s tests -v
```

Ассемблер: `-i` — YAML, `-o` — бинарный файл, `--test` — байты.
Интерпретатор: `-i` — бинарный файл, `-o` — CSV,
`--start`, `--end` — включительные границы адресов.
Файлы copy.yaml и xor.yaml демонстрируют копирование и XOR.
vector1–3.yaml решают итоговую задачу на трёх наборах данных.
Для Linux: `PYTHONPATH=src python -m unittest discover -s tests -v`.
