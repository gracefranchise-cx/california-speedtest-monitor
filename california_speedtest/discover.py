import speedtest
from collections import Counter
import math
def main():
    client = speedtest.Speedtest(timeout=15, secure=True)
    info = client.config.get("client", {})
    print("Client metadata:", {k: info.get(k) for k in ("isp","lat","lon","country")})
    servers = client.get_servers()
    rows = sorted([(d,s) for d,g in servers.items() for s in g],key=lambda x:x[0])
    print("Total servers:",len(rows))
    print("Countries:",Counter(s.get("country") for d,s in rows))
    for d,s in rows[:30]:
        print(round(d,1), "km", {k:s.get(k) for k in ("id","name","country","cc","sponsor","lat","lon")})
    print("Discovery finished; no bandwidth test performed.")
if __name__ == "__main__":
    main()
