OPERATIONS = {
    '+': 0,
    '-': 1,
    'AND': 2,
    'OR': 3,
    'XOR': 4
}

def pack_data(num1_bin, num2_bin, operation, result_bin='0'):
    """
    Pack two binary strings (up to 5 bits), a 3-bit operation, and a binary result (up to 6 bits)
    into a 24-bit binary string.

    Args:
        num1_bin (str): Binary string for num1 (≤5 bits)
        num2_bin (str): Binary string for num2 (≤5 bits)
        operation (str): One of '+', '-', 'and', 'or', 'xor'
        result_bin (str): Binary string for result (≤6 bits); default '0'

    Returns:
        str: 24-bit binary string
    """
    # Convert to integers
    num1 = int(num1_bin, 2)
    num2 = int(num2_bin, 2)
    result = int(result_bin, 2)
    op_code = OPERATIONS[operation]

    # Pack into 24 bits
    combined = (num1 << 14) | (num2 << 9) | (op_code << 6) | result
    return format(combined, '024b')


def unpack_data(binary_str):
    """
    Unpack a 24-bit binary string back into padded binary fields.

    Args:
        binary_str (str): 24-bit binary string

    Returns:
        tuple: (num1_bin, num2_bin, operation, result_bin)
    """
    if len(binary_str) != 24 or any(c not in '01' for c in binary_str):
        raise ValueError("Input must be a 24-bit binary string")

    combined = int(binary_str, 2)

    num1 = (combined >> 14) & 0b11111
    num2 = (combined >> 9) & 0b11111
    op_code = (combined >> 6) & 0b111
    result = combined & 0b111111

    reverse_ops = {v: k for k, v in OPERATIONS.items()}
    operation = reverse_ops.get(op_code, 'unknown')

    return (
        format(num1, '05b'),
        format(num2, '05b'),
        operation,
        format(result, '06b')
    )
if __name__ == "__main__":
    # Give values with <5 bits
    binary_msg = pack_data('101', '11', 'XOR', '0')  # 5 ^ 3 = 6
    print("Packed binary:", binary_msg)

    n1_bin, n2_bin, op, res_bin = unpack_data(binary_msg)
    print(f"Unpacked: num1={n1_bin}, num2={n2_bin}, op={op}, result={res_bin}")
