# Indian GST Calculator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Made in India](https://img.shields.io/badge/Made%20in-India-orange)

Calculate GST on a price using the real Indian GST slabs (0%, 5%, 12%, 18%, 28%).

## Features

- All five real GST slabs
- Exclusive and GST-inclusive price modes
- Optional CGST + SGST split
- Clear rupee breakdown of base, tax and total

## How to Run

```bash
python3 indian_gst_calculator.py
```

```bash
python3 indian_gst_calculator.py --price 1000 --slab 18 --split
```

No extra packages needed - Python standard library only.

## Example Output

```
Base price:   Rs 1000.00
GST @18%:    Rs 180.00
  CGST (9.0%): Rs 90.00
  SGST (9.0%): Rs 90.00
Total price:  Rs 1180.00
```

## Author

Shabd Vyas
