import socket 
import sys 
import argparse
import time 

def tcp_ping(host: str, port: int, timeout: float) -> tuple[bool, str]:
    ping_flag: bool = False 
    message: str = ""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        start = time.time()
        result: int = sock.connect_ex((host, port))
        end = time.time()

        if result == 0:
            response_time: float = end - start 
            ping_flag, message = True, f"Connection is Ok and tcp {host} and {port} is Reacheable {response_time: .1f}ms"
        else:
            ping_flag, message = False, f"Connection is not OK on {host} and {port}"

    except socket.gaierror as ge:
        ping_flag, message = False, f"Host is not reacheable {ge}"
    except socket.timeout as te:
        ping_flag, message = False, f"Timeout Error {te}"
    except socket.error as e:
        ping_flag, message = False, "Unknow kind of error {e}"
    finally:
        if sock:
            sock.close()

    return ping_flag, message


def udp_ping(host: str, port: int, timeout: float) -> tuple[bool, str]:
    ping_flag: bool = False 
    message: str = ""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(timeout)
        

        result: int = sock.sendto(b"ping", (host, port))
        try:
            b, rsp = sock.recvfrom(1024)
            print(f"Byte value is {b} and Rsp is {rsp}")
        except socket.timeout as te:
            ping_flag, message = False, f"Timeout Error {te}"
    
    except socket.gaierror as ge:
        ping_flag, message = False, f"Host is not reacheable {ge}"
    except socket.error as e:
        ping_flag, message = False, "Unknow kind of error {e}"
    finally:
        if sock:
            sock.close()

    return ping_flag, message




if __name__ == "__main__":
    args = argparse.ArgumentParser(description="this program use for checking port is open or reacheable")
    args.add_argument("--host", type=str, help="flag for host value")
    args.add_argument("--port",type=int, help="flag for port value")
    args.add_argument("--protocol", type=str, help="flag for protocol value")
    args.add_argument("--timeout",type=float, default=5., help="flag for timeout value")

    arg = args.parse_args()


    print(f"host value is {arg.host}")
    print(f"Port value is {arg.port}")
    print(f"protocol value is {arg.protocol}")
    print(f"timeout value is {arg.timeout}")

    if arg.port <= 1 or arg.port >= 65535:
        print("this port value is not true please select correct one")
        sys.exit(1)

    if arg.protocol == "tcp":
        _, message = tcp_ping(arg.host, arg.port, arg.timeout)
        print(message)
    elif arg.protocol == "udp":
        _, message = udp_ping(arg.host, arg.port, arg.timeout)
        print(message)
    