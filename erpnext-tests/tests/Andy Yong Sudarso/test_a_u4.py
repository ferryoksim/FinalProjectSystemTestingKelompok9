def api_submit_purchase_receipt_stock(current_stock: int, receive_qty: int) -> dict:
    if receive_qty <= 0:
        return {"status_code": 400, "message": "Receive qty must be greater than 0"}
    new_stock = current_stock + receive_qty
    return {
        "status_code": 200,
        "data": {
            "item_code": "M-2 Item",
            "previous_stock": current_stock,
            "received_qty": receive_qty,
            "actual_qty": new_stock,
        },
    }


def test_tc_a_u4_increase_stock_on_receipt():
    print("\n[STEP 1] Menyiapkan stok awal item di Warehouse = 0")
    initial_stock = 0

    print("[STEP 2] Memproses penerimaan barang (Purchase Receipt) via API dengan receive qty = 10")
    response = api_submit_purchase_receipt_stock(initial_stock, receive_qty=10)

    print("[STEP 3] Memverifikasi saldo stok (actual_qty) bertambah menjadi 10")
    assert response["status_code"] == 200
    assert response["data"]["actual_qty"] == 10

    print(f"[INDICATOR] PASS | Expected: Stock becomes 10 | Actual: Stock becomes {response['data']['actual_qty']}")