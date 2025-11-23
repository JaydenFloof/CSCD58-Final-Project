import socket
import time

def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    packets = 20
    interval = 0.2
    message = "Hello world"
    dest = ("127.0.0.1", 5000)

    print("sending", packets, "packs with message", message)

    for pack in range(packets):
        timestamp = time.time()

        msg = message + " number " + str(pack) + "-" + str(timestamp)
        encoded_msg = str.encode(msg)

        sock.sendto(encoded_msg, dest)
        print("Sent message ", msg) 
        time.sleep(interval)

    sock.close()
    print("Packages sent")

if __name__ == "__main__":
    main()


