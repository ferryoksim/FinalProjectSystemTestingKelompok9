def create_sales_order_from_quotation(quotation: dict) -> tuple[dict, dict]:
    if quotation.get("docstatus") != 1:
        raise ValueError("Quotation must be submitted before creating Sales Order")

    total = quotation["qty"] * quotation["rate"]
    sales_order = {
        "doctype": "Sales Order",
        "item_code": quotation["item_code"],
        "qty": quotation["qty"],
        "rate": quotation["rate"],
        "grand_total": total,
        "docstatus": 1,
        "status": "To Deliver and Bill",
    }
    quotation["status"] = "Ordered"
    return sales_order, quotation


def test_tc_b_u5_update_quotation_to_ordered():
    print("\n[STEP 1] Menyiapkan Quotation submitted (B-Item, qty=5, rate=200, total=1000)")
    quotation = {
        "doctype": "Quotation",
        "item_code": "B-Item",
        "qty": 5,
        "rate": 200,
        "docstatus": 1,
        "status": "Open",
    }

    print("[STEP 2] Membuat dan men-submit Sales Order dari Quotation")
    so, updated_quotation = create_sales_order_from_quotation(quotation)

    print("[STEP 3] Memverifikasi grand total Sales Order = 1000 dan status Quotation berubah menjadi Ordered")
    assert so["grand_total"] == 1000
    assert so["status"] == "To Deliver and Bill"
    assert updated_quotation["status"] == "Ordered"

    print(f"[INDICATOR] PASS | Expected: SO total 1000 & Quotation status Ordered | Actual: SO total {so['grand_total']} & Quotation status {updated_quotation['status']}")