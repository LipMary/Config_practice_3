import json
import sys

CMD_SIZE = 5
OPCODES = {
    "load_const": 12,
    "read_mem": 9,
    "write_mem": 4,
    "bit_not": 3,
}


def parse_program(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        raw_cmds = json.load(f)
    ir = []
    for item in raw_cmds:
        op_name = item["op"]
        if op_name not in OPCODES:
            raise ValueError(f"Неизвестная команда: {op_name}")
        ir.append({"A": OPCODES[op_name], "B": item.get("B", 0)})
    return ir


def encode_instruction(cmd):
    val = (cmd["A"] & 0x1F) | (cmd["B"] << 5)
    return val.to_bytes(CMD_SIZE, byteorder="little")


def main():
    if len(sys.argv) < 3:
        print("Использование: python3 src/assembler.py <src.json> <out.bin> [--test]")
        sys.exit(1)

    src_path = sys.argv[1]
    out_path = sys.argv[2]
    test_mode = "--test" in sys.argv

    ir = parse_program(src_path)
    binary = bytearray()
    for cmd in ir:
        binary.extend(encode_instruction(cmd))

    with open(out_path, "wb") as f:
        f.write(binary)

    print(f"Размер двоичного файла: {len(binary)} байт")

    if test_mode:
        for idx, cmd in enumerate(ir):
            chunk = binary[idx * CMD_SIZE : (idx + 1) * CMD_SIZE]
            hex_str = ", ".join(f"0x{b:02X}" for b in chunk)
            print(f"A={cmd['A']}, B={cmd['B']} -> {hex_str}")


if __name__ == "__main__":
    main()
