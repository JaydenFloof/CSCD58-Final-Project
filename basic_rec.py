import socket
import time

def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    sock.bind(("0.0.0.0", 5000))
    sock.settimeout(1.0)
    print("Listening on port 5000\n")
    current = 0
    packets = 20

    current_time = time.time()
    inital_time = time.time()
    interval = 10


    while(current_time <= inital_time + interval):
        current_time = time.time()
        
        try:
            data, addr = sock.recvfrom(4096)
        except socket.timeout:
            continue
        
        timestamp = time.time()
        data_decoded = data.decode()

        split_data = data_decoded.split("-")
        message = split_data[0]

        delay = timestamp - float(split_data[1])
        delay = round(delay * 1000, 2)
        
        print("Got message from addr", addr, "with message", message)
        print("message sent with delay", delay, "\n")
        current += 1

    print("\n Exprected", packets, "packets, received", current)
    sock.close()

if __name__ == "__main__":
    main()