def crc(data):
    c = 0xFFFF                          # start value
    for b in data:
        c ^= b << 8                     # byte goes on top
        for _ in range(8):              # one step per bit
            c = ((c << 1) ^ (0x1021 if c & 0x8000 else 0)) & 0xFFFF
    return c

data = input("Enter the data to transmit: ").encode()
value = crc(data)
frame = data + value.to_bytes(2, "big")     # append CRC = frame
print("Original data :", data.decode())
print(f"CRC-CCITT : 0x{value:04X}")
print("Transmitted frame (hex):", frame.hex().upper())
received = bytearray(frame)
if input("Do you want to introduce an error? (y/n): ").lower() == "y":
    received[0] ^= 0x01                 # flip one bit
    print("One bit was changed to simulate a transmission error.")
print("Received frame (hex):", bytes(received).hex().upper())
print("Result:", "No error detected." if crc(bytes(received)) == 0
      else "Error detected in the received data.")
