class CRC:
    def __init__(self):
        self.cdw = ''  # Stores the final codeword

    def xor(self, a, b):
        # Perform XOR operation between two binary strings
        result = []
        for i in range(1, len(b)):
            result.append('0' if a[i] == b[i] else '1')
        return ''.join(result)

    def crc(self, message, key):
        # Perform Modulo-2 division
        pick = len(key)
        tmp = message[:pick]

        while pick < len(message):
            if tmp[0] == '1':
                tmp = self.xor(key, tmp) + message[pick]
            else:
                tmp = self.xor('0' * pick, tmp) + message[pick]
            pick += 1

        if tmp[0] == '1':
            tmp = self.xor(key, tmp)
        else:
            tmp = self.xor('0' * pick, tmp)

        return tmp  # The CRC remainder

    def encoded_data(self, data, key):
        # Append zeros, compute remainder, and form codeword
        l_key = len(key)
        appended_data = data + '0' * (l_key - 1)
        remainder = self.crc(appended_data, key)
        codeword = data + remainder
        self.cdw = codeword
        # print("Remainder:", remainder)
        print("Encoded Data (Codeword):", codeword)
        return codeword

    def receiver_side(self, key, received_data):
        # Check CRC at receiver side
        checkword = self.crc(received_data, key)
        print("Checkword:", checkword)
        if checkword == '0' * (len(key)-1):
            print("✅ No Error Detected")
            return (received_data[:-(len(key) - 1)],True)  # Return original data and True for no error
            
        else:
            print("❌ Error Detected")
            return (received_data[:-(len(key) - 1)],False)
        

# # data = '100100'
# # key = '1101'

# # c = CRC()

# # # Sender Side
# # codeword = c.encoded_data(data, key)
# # print('---------------')

# # # Receiver Side (simulate receiving same codeword)
# # c.receiver_side(key, codeword)
# # msg = "1 0 +"
# # binary_msg = ' '.join(format(ord(char), '08b') for char in msg if char != ' ')
# # print(binary_msg)
# binary_data = "001100010011000000101011"

# # Split the binary data into 8-bit chunks
# chunks = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]

# # Convert each 8-bit chunk to a character
# decoded_message = ' '.join(chr(int(chunk, 2)) for chunk in chunks)

# print(decoded_message)

