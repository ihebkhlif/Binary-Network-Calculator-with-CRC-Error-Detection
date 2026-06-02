import socket
import threading
from crc import CRC
from packing import pack_data
import tkinter as tk
from tkinter import messagebox

def get_binary_input1():
    while True:
        user_input = Entry1.get();
        if all(c in '01' for c in user_input) and len(user_input) > 0:
            return (user_input,True)
        else:
            tk.messagebox.showerror("error ","Invalid input. Please enter a binary number (only 0s and 1s).")
            return (user_input,False)

def get_binary_input2():
    while True:
        user_input = Entry2.get();
        if all(c in '01' for c in user_input) and len(user_input) > 0:
            return (user_input,True)
        else:
            tk.messagebox.showerror("error ","Invalid input. Please enter a binary number (only 0s and 1s).")
            return (user_input,False)

def get_operation():
    while True:
        op = Entry3.get()
        if op.upper() in {'+', '-', "AND", "OR", "XOR"}:
            return op.upper(),True
        else:
            tk.messagebox.showerror("error ","Invalid operation. Please enter one of +, -, AND, OR, XOR.")
            return op,False
            break


module_HOST = "127.0.0.1"  # The server's hostname or IP address
module_PORT = 65433  # The port used by the server

client_HOST = "127.0.0.1"
client_PORT = 65432  # The port used by the client

def receive():
    """Listen for responses from the server continuously."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
        listener.bind((client_HOST, client_PORT))
        listener.listen(1)
        print(f"[Client] Listening for response on {client_HOST}:{client_PORT}")
        conn, _ = listener.accept()
        with conn:
            data = conn.recv(1024)
            print(f"[Client] Received response: {data.decode()}")


def send():
    x,test1=get_binary_input1()
    if not test1:
        print("Invalid first binary input. Please try again.")
        return
    y,test2=get_binary_input2()
    if not test2:
        print("Invalid second binary input. Please try again.")
        return
    op=get_operation()
    if not op[1]:
        print("Invalid operation. Please try again.")
        return
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s1:
        s1.connect((module_HOST, module_PORT))
        
        result="0"
        binary_msg=pack_data(x, y, op[0].upper(),result)
        c=CRC()
        key = '1101'
        codeword = c.encoded_data(binary_msg, key)
        s1.sendall(codeword.encode())
        threading.Thread(target=receive, daemon=True).start()
    #input("[Client] Press Enter to exit...\n")
    

# Start background listener before sending

#with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
 #   s.connect((module_HOST, module_PORT)) 

    
root = tk.Tk()
root.title("Socket Calculator Client")

tk.Label(root, text="First Binary entry (Only 0s and 1s)").pack(pady=(10,0))
Entry1 = tk.Entry(root,width=40)
Entry1.pack(padx=5)

tk.Label(root, text="Second Binary entry (Only 0s and 1s)").pack(pady=(10,0))
Entry2 = tk.Entry(root,width=40)
Entry2.pack(padx=5)

tk.Label(root, text="Operation Selection").pack(pady=(10,0))
Entry3 = tk.Entry(root,width=40)
Entry3.pack(padx=5)

tk.Button(root,text="Send Data to Server",command=send).pack(pady=20)

root.mainloop()

