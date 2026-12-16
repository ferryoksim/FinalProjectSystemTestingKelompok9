def create_and_submit_purchase_receipt(po: dict, receive_qty: int) -> tuple[dict, dict]:
    if receive_qty <= 0 or receive_qty > po["qty"]:
        raise ValueError("Invalid receive quantity")
    pr = {
        "doctype": "Purchase Receipt",
        "purchase_order": po["name"],
        "item_code": po["item_code"],
        "qty": receive_qty,
        "docstatus": 1,
        "status": "To Bill",
    }
    if receive_qty == po["qty"]:
        po["status"] = "To Bill"
    return pr, po


def test_tc_a_u2_create_purchase_receipt():
    print("\n[STEP 1] Menyiapkan Purchase Order aktif (M-2 Item, qty: 10, status: To Receive and Bill)")
    po = {"name": "PUR-ORD-001", "item_code": "M-2 Item", "qty": 10, "status": "To Receive and Bill"}

    print("[STEP 2] Membuat dan men-submit Purchase Receipt dari PO dengan qty = 10")
    pr, updated_po = create_and_submit_purchase_receipt(po, receive_qty=10)

    print("[STEP 3] Memverifikasi Purchase Receipt berstatus Submitted (docstatus=1) dan status PO menjadi To Bill")
    assert pr["docstatus"] == 1
    assert pr["qty"] == 10
    assert updated_po["status"] == "To Bill"

    print(f"[INDICATOR] PASS | Expected: Submitted; PO status becomes To Bill | Actual: Submitted (docstatus={pr['docstatus']}); PO status {updated_po['status']}")