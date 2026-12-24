#APPLICATION ENTRY POINT
from probes.http_probe import http_probe
from probes.tcp_probe import tcp_probe

def main():
    print("NETWATCH v0.1")
    print("-------------------")

    results = [ #store each probe's returned dictionaries into a list[]
        tcp_probe("127.0.0.1", 8000),
        tcp_probe("127.0.0.1", 9000),
        http_probe("http://127.0.0.1:8000")
    ]

    #loops through each dictionary (results[result] one by one and displays info)
    for result in results:
        status = result["status"].upper()

        if "url" in result: #first assume HTTP probe
            target = result["url"] #if dictionary contains url key use as target
        else:
            target = f'{result["host"]}:{result["port"]}' #else assume it is a TCP probe with host/port

        if result["status"] == "ONLINE": #if online, show resutls of probe(s)
            print(f'[{status}] {target} {result["latency_ms"]} ms')
        else: #print error status
            print(f'[{status}] {target} {result["error"]}')


if __name__ == "__main__": 
    main()