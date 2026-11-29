def crcDivision(data, generator, dataLen, genLen):
    i = 0
    while i <= dataLen - genLen:
        if data[i] == '1':
            for j in range(genLen):
                data[i + j] = '0' if data[i + j] == generator[j] else '1'
        i += 1


def main():
    generator = input("Enter the generation polynomial:\n")
    genLen = len(generator)

    print("Generator polynomial is CRC-CCITT:", generator)

    message = input("Enter the message:\n")
    msgLen = len(message)

    # Append zeros to the message
    temp = list(message)

    for i in range(genLen - 1):
        temp.append('0')

    print("\nMessage polynomial appended with zeros:")
    print("".join(temp))

    # Perform CRC division
    crcDivision(temp, generator, len(temp), genLen)

    # Extract checksum
    print("Checksum (remainder):")
    checksum = ""

    for i in range(msgLen, msgLen + genLen - 1):
        checksum += temp[i]

    print(checksum)

    # Append checksum to original message
    message = message + checksum

    print("\nMessage with checksum appended:")
    print(message)

    # Receive the transmitted message
    received = input("Enter the received message:\n")

    # Perform CRC checking
    temp = list(received)

    crcDivision(temp, generator, len(temp), genLen)

    # Check remainder
    error = 0

    for i in range(len(received) - genLen + 1, len(received)):
        if temp[i] != '0':
            error = 1
            break

    if error == 0:
        print("Received polynomial is error-free")
    else:
        print("Received polynomial contains error")


main()