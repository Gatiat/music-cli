#!/bin/bash

echo "Вызов справки"
python main.py --help

echo "\n Режим process"
python main.py -i data/input.py -o data/output.json --mode process --genre rock

echo "\n Режим analyze"
python main.py -i data/input.json --mode analyze

echo "\n Проверка ошибки"
python main.py -i data/m.json
echo "Код выхода $?"