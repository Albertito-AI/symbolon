"""Explain discrepancies between two synthetic invoice-v1 records."""

import re

DESCRIPTION = (
    "Compare two fictional TEST invoices by line ID. Explain changes in quantities, "
    "unit prices, ordering and totals, including offsetting errors hidden by a matching total."
)
ID = {"type": "string", "minLength": 1, "maxLength": 64}
LIMIT = 2**53 - 1
AMOUNT = {"type": "integer", "minimum": 0, "maximum": LIMIT}
LINE = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "line_id": ID, "quantity": {"type": "integer", "minimum": 1, "maximum": 100000},
        "unit_minor": AMOUNT,
    },
    "required": ["line_id", "quantity", "unit_minor"],
}
INVOICE = {
    "type": "object", "additionalProperties": False,
    "properties": {
        "invoice_id": ID, "currency": {"type": "string", "enum": ["TEST"]},
        "items": {"type": "array", "minItems": 1, "maxItems": 64, "items": LINE},
        "total_minor": AMOUNT,
    },
    "required": ["invoice_id", "currency", "items", "total_minor"],
}
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "properties": {"reference": INVOICE, "delivery": INVOICE},
    "required": ["reference", "delivery"],
}
EXAMPLE = {
    "reference": {"invoice_id": "INV-001", "currency": "TEST", "total_minor": 3000,
                  "items": [{"line_id": "line-1", "quantity": 2, "unit_minor": 1500}]},
    "delivery": {"invoice_id": "INV-001", "currency": "TEST", "total_minor": 3000,
                 "items": [{"line_id": "line-1", "quantity": 3, "unit_minor": 1000}]},
}


def _lines(invoice):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", invoice["invoice_id"]):
        raise ValueError("Unsupported invoice ID")
    lines = {}
    for item in invoice["items"]:
        key = item["line_id"]
        if key in lines or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", key):
            raise ValueError("Invalid or duplicate line ID")
        lines[key] = (item["quantity"], item["unit_minor"])
    total = sum(q * unit for q, unit in lines.values())
    if total > LIMIT:
        raise ValueError("Computed invoice total exceeds invoice-v1 safe integer range")
    return lines, total


def analyse(data: dict) -> dict:
    ref, delivery = data["reference"], data["delivery"]
    old, before = _lines(ref)
    new, after = _lines(delivery)
    changes = []
    for key in sorted(old.keys() | new.keys()):
        if old.get(key) == new.get(key):
            continue
        q0, u0 = old.get(key, (0, 0))
        q1, u1 = new.get(key, (0, 0))
        changes.append({
            "line_id": key,
            "change": "added" if key not in old else "removed" if key not in new else "modified",
            "quantity_delta": q1 - q0, "unit_minor_delta": u1 - u0,
            "subtotal_delta_minor": q1 * u1 - q0 * u0,
        })
    return {
        "invoice_id_changed": ref["invoice_id"] != delivery["invoice_id"],
        "shared_lines_reordered": ([k for k in old if k in new] != [k for k in new if k in old]),
        "changes": changes, "computed_delta_minor": after - before,
        "reference_declared_minus_computed": ref["total_minor"] - before,
        "delivery_declared_minus_computed": delivery["total_minor"] - after,
        "next": "Inspect differences against the retained reference and run the invoice-v1 "
                "verifier. TEST arithmetic only. No authentication or payment authority.",
    }
