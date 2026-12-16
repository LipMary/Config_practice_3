import json
import sys

CMD_SIZE = 5
MEM_SIZE = 1024


def decode_instruction(chunk):
    val = int.from_bytes(chunk, byteorder="little")
    a_field = val & 0x1F
    b_field = val >> 5
    return a_field, b_field


def run_uvm(binary_data):
    code_mem = [
        binary_data[i : i + CMD_SIZE]
        for i in range(0, len(binary_data), CMD_SIZE)
    ]
    data_mem = [0] * MEM_SIZE
    stack = []

    for instr in code_mem:
        op_a, op_b = decode_instruction(instr)
        if op_a == 12:
            stack.append(op_b)
        elif op_a == 9:
            stack.append(data_mem[op_b])
        elif op_a == 4:
            addr = stack.pop()
            val = stack.pop()
            data_mem[addr] = val
        elif op_a == 3:
            addr = stack.pop() + op_b
            stack.append(~data_mem[addr])
    return data_mem


def main():
    if len(sys.argv) < 5:
        print("Использование: interpreter.py <in.bin> <dump.json> <start> <end>")
        sys.exit(1)

    bin_path = sys.argv[1]
    dump_path = sys.argv[2]
    start_addr = int(sys.argv[3])
    end_addr = int(sys.argv[4])

    with open(bin_path, "rb") as f:
        binary_data = f.read()

    memory = run_uvm(binary_data)
    dump = {
        str(addr): memory[addr]
        for addr in range(start_addr, end_addr + 1)
    }

    with open(dump_path, "w", encoding="utf-8") as f:
        json.dump(dump, f, indent=2)
    print(f"Дамп памяти сохранен в {dump_path}")


if __name__ == "__main__":
    main()
