import socket
from flipping import *

# Server B listens for the client
module_HOST = '127.0.0.1'
module_PORT = 65433  # Port where Server B listens

# Server A's details (Server A will be the next stop for the data)
SERVER_HOST = '127.0.0.1'
SERVER_PORT = 65434  # Port where Server A listens

def forward_to_SERVER(client_data):
    """Forward data to Server A."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as SERVER_socket:
        SERVER_socket.connect((SERVER_HOST, SERVER_PORT))
        SERVER_socket.sendall(client_data.encode())  # Send data to A
        print(f"[Server B] Forwarded data to Server A: {client_data}")

def handle_client(client_conn):
    """Handle the incoming client connection."""
    with client_conn:
        rawdata = client_conn.recv(1024).decode()  # Receive data from client
        modified_data = flip_bit_randomly(rawdata)
        print(f"[Server B] Received from client: {modified_data}")

        # Forward the message to Server A
        forward_to_SERVER(modified_data)

# Server B listening

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as module_socket:
    module_socket.bind((module_HOST, module_PORT))
    module_socket.listen(5)  # Allow up to 5 clients to wait for connection
    print(f"[Server B] Listening for incoming connections on {module_HOST}:{module_PORT}")

    while True:
        client_conn, client_addr = module_socket.accept()
        print(f"[Server B] Connected to client at {client_addr}")
        handle_client(client_conn)  # Handle each client connection

