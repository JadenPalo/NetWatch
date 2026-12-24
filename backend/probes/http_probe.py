#TESTS HTTP SERVICES
import time
import requests

def http_probe(url, timeout=3):
    t_start = time.perf_counter() #time start
    try:
        response = requests.get( #uses request: GET to open TCP connection 
            url,
            timeout=timeout
        )

        t_end = time.perf_counter() #time stop

        healthy = 200 == response.status_code < 300
        
        return{
            "url": url,
            "status": "ONLINE",
            "status_code": response.status_code, #return HTTP response 
            "latency_ms": (t_end - t_start) * 1000, #return time elapsed
            "error": None if healthy else f"HTTP {response.status_code}"
        }
    except requests.RequestException as error:
        return{
            "url": url,
            "status": "OFFLINE",
            "status_code": "NONE",
            "latency_ms": "NONE", 
            "error": str(error)
        }

if __name__ == "__main__":
    result = http_probe(
        "http://127.0.0.1:8000"
    )

    print(result)