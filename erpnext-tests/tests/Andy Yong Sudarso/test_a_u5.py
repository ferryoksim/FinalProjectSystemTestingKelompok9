def receive_goods(po: dict, qty: int) -> str:
    if po["received_qty"] + qty > po["ordered_qty"]:
        raise ValueError("Received qty cannot exceed ordered qty")
    po["received_qty"] += qty
    if po["received_qty"] < po["ordered_qty"]:
        po["status"] = "To Receive and Bill"
    else:
        po["status"] = "To Bill"
    return po["status"]


def test_tc_a_u5_update_po_status_after_receipt():
    print("\n[STEP 1] Menyiapkan Purchase Order dengan total qty = 10")
    po = {"name": "PUR-ORD-005", "ordered_qty": 10, "received_qty": 0, "status": "To Receive and Bill"}

    print("[STEP 2] Melakukan penerimaan parsial pertama sebanyak qty = 4")
    status_after_4 = receive_goods(po, 4)
    assert po["received_qty"] == 4
    assert status_after_4 == "To Receive and Bill"

    print("[STEP 3] Melakukan penerimaan kedua sebanyak qty = 6 (total diterima = 10)")
    status_after_10 = receive_goods(po, 6)
    assert po["received_qty"] == 10
    assert status_after_10 == "To Bill"

    print(f"[INDICATOR] PASS | Expected: After 4: To Receive and Bill. After 10: To Bill | Actual: After 4: {status_after_4}. After 10: {status_after_10}")