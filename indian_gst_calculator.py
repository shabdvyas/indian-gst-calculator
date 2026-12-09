"""Indian GST Calculator - calculate GST on a price using real GST slabs.

Stdlib only. GST slabs in India: 0%, 5%, 12%, 18%, 28%.
Run:  python3 indian_gst_calculator.py --price 1000 --slab 18
       python3 indian_gst_calculator.py --price 1180 --slab 18 --inclusive
       python3 indian_gst_calculator.py --price 500 --slab 5 --split
"""
import argparse
import sys

SLABS = [0, 5, 12, 18, 28]


def calculate(price, slab, inclusive, split):
    if slab not in SLABS:
        print(f"Error: slab must be one of {SLABS}.")
        return 1
    if price < 0:
        print("Error: price cannot be negative.")
        return 1
    if inclusive:
        base = price / (1 + slab / 100)
        gst = price - base
    else:
        base = price
        gst = price * slab / 100
    total = base + gst
    print(f"Base price:   Rs {base:.2f}")
    print(f"GST @{slab}%:    Rs {gst:.2f}")
    if split:
        print(f"  CGST ({slab / 2}%): Rs {gst / 2:.2f}")
        print(f"  SGST ({slab / 2}%): Rs {gst / 2:.2f}")
    print(f"Total price:  Rs {total:.2f}")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description="Indian GST Calculator")
    p.add_argument("--price", type=float, required=True, help="Price in rupees")
    p.add_argument("--slab", type=int, required=True, help="GST slab: 0, 5, 12, 18 or 28")
    p.add_argument("--inclusive", action="store_true", help="Price already includes GST")
    p.add_argument("--split", action="store_true", help="Split GST into CGST + SGST")
    p.add_argument("--list-slabs", action="store_true", help="List GST slabs")
    args = p.parse_args(argv)
    if args.list_slabs:
        print("GST slabs in India: " + ", ".join(f"{s}%" for s in SLABS))
        return 0
    return calculate(args.price, args.slab, args.inclusive, args.split)


if __name__ == "__main__":
    sys.exit(main())
