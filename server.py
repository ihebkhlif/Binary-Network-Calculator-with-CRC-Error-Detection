import socket
from crc import CRC
from packing import unpack_data
def binary_op(x,y,op: str) -> str:
    # Convert binary strings to integers
    x_int = int(x, 2)
    y_int = int(y, 2)
    op = op.strip().upper()

    # Perform operation
    if op == '+':
        result = x_int + y_int
    elif op == '-':
        result = x_int - y_int
    elif op == 'AND':
        result = x_int & y_int
    elif op == 'OR':
        result = x_int | y_int
    elif op == 'XOR':
        result = x_int ^ y_int
    else:
        return "Invalid operation"

    # Return result as binary string (without '0b' prefix)
    x_bin = format(x_int, '05b')
    y_bin = format(y_int, '05b')
    result_bin = format(result, '06b')

    return f"{x_bin} {op} {y_bin} = {result_bin}"


HOST = "127.0.0.1"
PORT = 65434
client_HOST = "127.0.0.1"
client_PORT = 65432  # The port used by the client

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Optional but good practice
s.bind((HOST, PORT))
s.listen(10)

print(f"Server listening on {HOST}:{PORT}")

while True:
    conn, addr = s.accept()
    with conn:
        print(f"Connected by {addr}",flush=True)
        data = conn.recv(1024)
        print(f"Raw received: {data!r}")  # DEBUG
        if data:
            decoded = data.decode('utf-8').strip()
            print(f"Received: {decoded!r}", flush=True)
        try:
            c=CRC()
            key = '1101'
            ope=c.receiver_side(key, decoded)
            if ope[1] == False:
                data_to_send = 'Error detected in the received data.'
            else:
                print(f"Decoded data: {ope[0]}", flush=True)
                data=unpack_data(ope[0])
                print(data, flush=True)

                x, y, op ,resultat= data 
                print(f"x = {x}, y = {y}, op = {op}", flush=True)
                data_to_send = binary_op(x, y, op)
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
                client_socket.connect((client_HOST, client_PORT))
                client_socket.sendall(str(data_to_send).encode())
                print(f"Sent result to client: {data_to_send}", flush=True)

        except ValueError:
            conn.sendall(b"Invalid input format")

        # Connection will automatically close due to `with conn`