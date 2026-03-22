
## Čo projekt robí
Tento projekt obsahuje funkcie na prácu s kružnicami.  
Hlavné funkcie:

- `has_intersection(c1, c2)` – zisťuje, či sa dve kružnice pretínajú a koľko majú prienikov.
- `radius_sum(r1, r2)` – spočíta súčet polomerov dvoch kružníc.

Projekt obsahuje aj testy, ktoré overujú správnosť týchto funkcií.

---

## Štruktúra projektu
circles_project/
├── README.md
├── src/
│   └── circles_project/
│       ├── init.py
│       └── circles_stats.py
└── tests/
└── test_circles_stats.py

- `src/` → produkčný kód
- `tests/` → testy pre pytest
- `README.md` → popis projektu

---

## Ako spustiť projekt

1. Otvor terminál a prejdi do koreňového priečinka projektu:

```bash
cd /cesta/k/projektu/circles_project

2. Spusti Python a načítaj funkcie:
python3
>>> from circles_project.circles_stats import has_intersection, radius_sum
>>> # používanie funkcií podľa potreby

Ako spustiť testy

Projekt obsahuje testy napísané pomocou pytest:
# spustí všetky testy
pytest

# alebo konkrétny testovací súbor
pytest tests/test_circles_stats.py

•	Testujú funkciu has_intersection aj radius_sum.