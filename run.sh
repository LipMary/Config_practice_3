#!/bin/bash
python3 src/assembler.py tests/copy_array.json program.bin --test
python3 src/interpreter.py program.bin dump.json 0 15
