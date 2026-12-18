#  Unit: 2 | Question: 2.1 (Helper)

from datetime import datetime
import math


def calculate_subtotal(cart: list[dict], inventory: dict) -> float:
    return sum(inventory[item["code"]]["price"] * item["qty"] for item in cart)


def tier_discount_rate(subtotal: float) -> float:
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def compute_invoice_totals(cart: list[dict], inventory: dict, gst_rate: float = 0.18) -> dict:
    subtotal = calculate_subtotal(cart, inventory)
    disc_rate = tier_discount_rate(subtotal)
    discount = subtotal * disc_rate
    taxable = subtotal - discount
    gst = taxable * gst_rate
    total = math.ceil((taxable + gst) * 100) / 100
    return {
        "subtotal": round(subtotal, 2),
        "discount_rate": disc_rate,
        "discount": round(discount, 2),
        "gst": round(gst, 2),
        "total": total,
    }


def format_invoice(cart: list[dict], inventory: dict, promo_categories: set[str]) -> str:
    purchased_cats = {inventory[item["code"]]["category"] for item in cart}
    matched_promos = purchased_cats & promo_categories
    totals = compute_invoice_totals(cart, inventory)

    lines = [
        "================ INVOICE ================",
        f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "-----------------------------------------",
    ]
    for item in cart:
        info = inventory[item["code"]]
        line_total = info["price"] * item["qty"]
        lines.append(f"{item['code']} | {info['name']} x{item['qty']} = {line_total:.2f}")
    lines.extend([
        "-----------------------------------------",
        f"Categories bought: {sorted(purchased_cats)}",
        f"Promo categories matched: {sorted(matched_promos)}",
        f"Subtotal: {totals['subtotal']:.2f}",
        f"Discount ({totals['discount_rate']*100:.0f}%): -{totals['discount']:.2f}",
        f"GST (18%): +{totals['gst']:.2f}",
        f"Total Payable: {totals['total']:.2f}",
        "=========================================",
    ])
    return "\n".join(lines)