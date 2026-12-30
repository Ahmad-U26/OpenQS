"""OpenQS | Rectangular concrete slab takeoff.

Run with Python 3: python concrete.py
Enter length and width in metres and thickness in millimetres.
Use the combined area of non-overlapping full-depth openings.
The allowance applies to ordering only. No structural design is performed.

>>> slab(10, 5, 150, 2, 5)
(Decimal('7.2'), Decimal('7.560'))
>>> slab(4, 3, 100)
(Decimal('1.2'), Decimal('1.2'))
"""
from decimal import Decimal, InvalidOperation


def number(value):
    """Convert a measurement to a finite decimal."""
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Enter numbers without units or commas.") from exc
    if not result.is_finite():
        raise ValueError("Measurements must be finite.")
    return result


def slab(length_m, width_m, thickness_mm, openings_m2=0, allowance_pct=0):
    """Return net volume and volume including allowance, both in cubic metres."""
    length, width, depth, openings, allowance = map(
        number, (length_m, width_m, thickness_mm, openings_m2, allowance_pct)
    )
    if min(length, width, depth) <= 0:
        raise ValueError("All slab dimensions must be positive.")
    area = length * width
    if not 0 <= openings < area:
        raise ValueError("Openings must be non-negative and smaller than the slab.")
    if allowance < 0:
        raise ValueError("The allowance cannot be negative.")
    net = (area - openings) * depth / 1000
    return net, net * (1 + allowance / 100)


def main():
    print("OpenQS | Rectangular concrete slab")
    while True:
        try:
            net, order = slab(
                input("Length (m): "),
                input("Width (m): "),
                input("Thickness (mm): "),
                input("Full-depth openings (m²) [0]: ").strip() or 0,
                input("Extra allowance (%) [0]: ").strip() or 0,
            )
        except ValueError as error:
            print(f"{error} Please re-enter the slab details.")
            continue
        print(f"Net concrete:       {net:f} m³")
        print(f"Extra allowance:    {order - net:f} m³")
        print(f"With allowance:     {order:f} m³")
        break


if __name__ == "__main__":
    main()
