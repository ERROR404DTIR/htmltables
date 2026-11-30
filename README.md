# htmltables

![Animated banner](assets/banner.svg)

Extract HTML tables from local pages into normalized CSV payloads. No browser, service or third-party package is required.

## Run
```bash
python3 main.py page.html
python3 main.py page.html --output tables.json
```

## Tests
```bash
python3 -m unittest discover -s tests -v
```

Python 3.9+. MIT License.
