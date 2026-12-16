def create_po_from_material_request(mr: dict, rate: float) -> dict:
    if mr.get("docstatus") != 1:
        raise ValueError("Material Request must be submitted first")
    qty = mr["qty"]
    total = qty * rate
    return {
        "doctype": "Purchase Order",
        "material_request": mr["name"],
        "item_code": mr["item_code"],
        "qty": qty,
        "rate": rate,
        "grand_total": total,
        "status": "To Receive and Bill",
    }


def test_tc_a_u1_create_po_from_material_request():
    print("\n[STEP 1] Menyiapkan Material Request submitted (Item: M-2 Item, qty: 10)")
    mr = {"name": "MAT-MR-001", "item_code": "M-2 Item", "qty": 10, "docstatus": 1}

    print("[STEP 2] Membuat Purchase Order dari Material Request dengan rate = 50")
    po = create_po_from_material_request(mr, rate=50)

    print("[STEP 3] Memverifikasi qty PO = 10 dan grand total = 500")
    assert po["item_code"] == "M-2 Item"
    assert po["qty"] == 10
    assert po["grand_total"] == 500

    print(f"[INDICATOR] PASS | Expected: PO created with qty 10; total 500 | Actual: PO created with qty {po['qty']}; total {po['grand_total']}")