# catfact-python 🐱

Python client for Cat Facts API. Random cat facts, breed info. No API key needed.

## Quick Start

```python
from catfact import CatFactClient

client = CatFactClient()
print(client.random())         # Random cat fact
facts = client.facts(5)        # 5 random facts
breeds = client.breeds(10)     # 10 cat breeds
```

## Methods

| Method | Description |
|--------|-------------|
| `random()` | Single random cat fact |
| `facts(limit)` | Multiple random facts |
| `breeds(limit)` | Cat breed information |

## Related Projects

- [dog-ceo-python](https://github.com/spinov001-art/dog-ceo-python) — Dog images
- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis) — 50+ free APIs

## License

MIT


---

## Need a Custom Tool Built?

I build **production-ready scrapers, APIs, and data tools** — 88+ deployed on Apify, 270+ open-source repos.

📧 **[spinov001@gmail.com](mailto:spinov001@gmail.com)** — describe your project, get a free estimate in 2 hours.

🔧 **[Browse 88+ ready-made tools on Apify →](https://apify.com/knotless_cadence)**

