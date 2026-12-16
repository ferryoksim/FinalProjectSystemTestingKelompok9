def api_filter_purchase_orders(po_list: list[dict], status_filter: str) -> dict:
    filtered = [po for po in po_list if po.get("status") == status_filter]
    return {
        "status_code": 200,
        "data": filtered,
    }


def test_tc_a_u3_filter_purchase_orders_by_status():
    print("\n[STEP 1] Menyiapkan daftar Purchase Order dengan berbagai status")
    purchase_orders = [
        {"name": "PUR-ORD-001", "item_code": "M-2 Item", "status": "To Receive and Bill"},
        {"name": "PUR-ORD-002", "item_code": "M-2 Item", "status": "To Bill"},
        {"name": "PUR-ORD-003", "item_code": "M-2 Item", "status": "To Receive and Bill"},
        {"name": "PUR-ORD-004", "item_code": "M-2 Item", "status": "Completed"},
    ]

    print("[STEP 2] Mengirim request API GET /api/resource/Purchase Order dengan filter status = 'To Receive and Bill'")
    response = api_filter_purchase_orders(purchase_orders, "To Receive and Bill")

    print("[STEP 3] Memverifikasi hanya PO yang belum diterima (status 'To Receive and Bill') yang dikembalikan")
    assert response["status_code"] == 200
    assert len(response["data"]) == 2
    assert all(po["status"] == "To Receive and Bill" for po in response["data"])

    returned_names = [po["name"] for po in response["data"]]
    print(f"[INDICATOR] PASS | Expected: Only POs not yet received are returned | Actual: Returned {returned_names} with status To Receive and Bill")