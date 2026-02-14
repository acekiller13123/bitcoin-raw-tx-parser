def read_varint(hex_str, cursor):
    prefix = int(hex_str[cursor:cursor+2], 16)

    if prefix < 0xfd:
        return prefix, cursor + 2
    elif prefix == 0xfd:
        val = int.from_bytes(bytes.fromhex(hex_str[cursor+2:cursor+6]), "little")
        return val, cursor + 6
    elif prefix == 0xfe:
        val = int.from_bytes(bytes.fromhex(hex_str[cursor+2:cursor+10]), "little")
        return val, cursor + 10
    else:
        val = int.from_bytes(bytes.fromhex(hex_str[cursor+2:cursor+18]), "little")
        return val, cursor + 18


def little_endian_to_int(hex_str):
    return int.from_bytes(bytes.fromhex(hex_str), "little")


def satoshi_to_btc(v):
    return v / 100000000


def parse_transaction(raw_hex):
    tx = raw_hex.strip()
    cursor = 0

    print("\n=== Bitcoin Transaction Decoder ===")

    # version
    version = little_endian_to_int(tx[cursor:cursor+8])
    cursor += 8
    print("Version:", version)

    # detect segwit marker
    if tx[cursor:cursor+4] == "0001":
        print("SegWit Transaction: Yes")
        cursor += 4
    else:
        print("SegWit Transaction: No")

    # input count
    input_count, cursor = read_varint(tx, cursor)
    print("Inputs:", input_count)

    # skip inputs
    for _ in range(input_count):
        cursor += 64  # prev txid
        cursor += 8   # index

        script_len, cursor = read_varint(tx, cursor)
        cursor += script_len * 2

        cursor += 8   # sequence

    # output count
    output_count, cursor = read_varint(tx, cursor)
    print("Outputs:", output_count)

    print("\nOutput Values:")
    for i in range(output_count):
        value = little_endian_to_int(tx[cursor:cursor+16])
        cursor += 16

        script_len, cursor = read_varint(tx, cursor)
        cursor += script_len * 2

        print(f"Output {i+1}: {satoshi_to_btc(value)} BTC")


if __name__ == "__main__":
    raw_tx = input("Paste raw transaction hex:\n")
    parse_transaction(raw_tx)
