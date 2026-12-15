"""Ecommerce inventory reconciliation and payment discrepancy auditor."""

from __future__ import annotations


def reconcile_orders_and_payments(orders: list[dict], payments: list[dict]) -> dict:
    pay_map = {p["order_id"]: p for p in payments}
    discrepancies: list[dict] = []
    matched = 0
    for order in orders:
        oid = order["order_id"]
        pay = pay_map.get(oid)
        if not pay:
            discrepancies.append({"order_id": oid, "issue": "missing_payment"})
            continue
        if abs(float(order["total"]) - float(pay["amount"])) > 0.01:
            discrepancies.append({
                "order_id": oid,
                "issue": "amount_mismatch",
                "order_total": order["total"],
                "paid": pay["amount"],
            })
            continue
        matched += 1
    return {
        "total_orders": len(orders),
        "matched": matched,
        "discrepancies": discrepancies,
    }
