# Fix Regex LOA

## Probleme
`loa_m` retournait 0.0 car le regex ne matchait pas le format du PDF.

## Analyse
Format PDF reel:
- `LOA: 134' 3" (40.92m)` - valeur en metres entre parentheses
- `Length: 40.94m` - valeur directe

Regex original:
```python
pattern = rf"{keyword}\s*[:\-]?\s*([\d.,]+)\s*m"
```
Cherchait: `LOA: 40.5 m` (espace avant 'm')

## Solution
Deux patterns:
```python
# Pattern 1: value in parentheses like "LOA: 134' 3\" (40.92m)"
pattern1 = rf"{keyword}[^(]*\(([\d.,]+)\s*m\)"

# Pattern 2: direct value like "Length: 40.94m"
pattern2 = rf"{keyword}\s*[:\-]?\s*([\d.,]+)\s*m"
```

## Fichier modifie
`backend/services/brochure_parser.py` - fonction `extract_metric_value()`

## Test
Avant: `loa_m: 0.0`
Apres: `loa_m: 40.92`

## Date
2026-01-03
