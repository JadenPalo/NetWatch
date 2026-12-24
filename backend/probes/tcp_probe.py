#TESTS TCP SERVICES
import socket
import time



def tcp_probe(host: str, port: int, timeout: float = 3.0):
    t_start = time.perf_counter() #time of start
    try: #If connection success: return success, else record error and return offline
        with socket.create_connection(
            (host, port), #address - attempts to open a TCP connection to 127.0.0.1:8000
            timeout=timeout #if no connection within 3 seconds, timeout error
        ): 
            t_end = time.perf_counter() #time of end
        return{
            "host": host,
            "port": port,
            "status": "ONLINE", #Say server is online 
            "latency_ms": (t_end - t_start) * 1000, #total delay in milliseconds
            "error": "NONE",
        }  
    except OSError as error: #OSError is python's build in exception for OS and network errors
        return{
            "host": host,
            "port": port,
            "status": "OFFLINE",
            "latency_ms": "NONE",
            "error": str(error),
        }

    #Now that that is functional we need the probe to continously be online

def monitor_loop(targets: list[tuple[str, int]], interval: float = 5.0):
    print(f"Starting TCP monitor (every {interval} seconds). Ctrl + C to stop\n")
    try:
        while True:
            for host, port in targets: #print result every 5 seconds while it has proper targets
                result = tcp_probe(host, port) 
                print(result) 
                time.sleep(interval) 
    except KeyboardInterrupt:
        print("\nMonitoring stopped.")

if __name__ == "__main__": 
    targets = [
        ("127.0.0.1", 8000),
        ("127.0.0.1", 9000),
    ]
    monitor_loop(targets, interval=5.0)
        