"""Python client for Cat Facts API."""
import requests

class CatFactClient:
    def __init__(self, timeout=10):
        self.timeout = timeout

    def random(self):
        r = requests.get("https://catfact.ninja/fact", timeout=self.timeout)
        r.raise_for_status()
        return r.json()["fact"]

    def facts(self, limit=10):
        r = requests.get("https://catfact.ninja/facts", params={"limit": limit}, timeout=self.timeout)
        r.raise_for_status()
        return [f["fact"] for f in r.json()["data"]]

    def breeds(self, limit=10):
        r = requests.get("https://catfact.ninja/breeds", params={"limit": limit}, timeout=self.timeout)
        r.raise_for_status()
        return [{"breed": b["breed"], "country": b["country"], "origin": b["origin"],
                 "coat": b["coat"], "pattern": b["pattern"]} for b in r.json()["data"]]

if __name__ == "__main__":
    c = CatFactClient()
    print(f"Fact: {c.random()}")
    print(f"Breeds: {len(c.breeds(50))} loaded")
