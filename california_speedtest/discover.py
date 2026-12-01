import re
import speedtest
import sys

def main():
    client = speedtest.Speedtest(timeout=10, secure=True)
    servers = client.get_servers()
    candidates = []
    for distance, group in servers.items():
        for server in group:
            if server.get("country") == "United States" and re.search(r",\s*CA\s*$", server.get("name", ""), re.I):
                candidates.append((distance, server))
    print("California candidates:", len(candidates))
    for distance, server in sorted(candidates, key=lambda item: item[0]):
        print(server["id"], server["name"], server["sponsor"], round(distance, 1), "km")
    if not candidates:
        print("No eligible servers; no bandwidth test performed.")
        return 1
    print("Discovery complete; no download or upload test performed.")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print("Discovery failed:", str(exc))
        sys.exit(1)
