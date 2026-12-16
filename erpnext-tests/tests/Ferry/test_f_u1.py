class SalesOrder:
    def __init__(self, customer: str):
        self.customer = customer
        self.items = []
        self.docstatus = 0
        self.grand_total = 0.0
        self.status = "Draft"

    def add_item(self, item_code: str, qty: float, rate: float):
        self.items.append({"item_code": item_code, "qty": qty, "rate": rate, "amount": qty * rate})
        self.grand_total = sum(i["amount"] for i in self.items)

    def submit(self):
        assert self.customer and self.items, "Customer dan Items wajib diisi"
        self.docstatus = 1
        self.status = "To Deliver and Bill"


def test_tc_f_u1_create_sales_order():
    print("\n[STEP 1] Inisialisasi Sales Order untuk Customer: F-Customer")
    so = SalesOrder(customer="F-Customer")

    print("[STEP 2] Menambahkan Item: F-Item (qty=5, rate=100)")
    so.add_item(item_code="F-Item", qty=5, rate=100)

    print("[STEP 3] Melakukan Submit dokumen Sales Order")
    so.submit()

    expected = "Submitted (docstatus=1), total 500, status To Deliver and Bill"
    actual = f"Submitted (docstatus={so.docstatus}), total {int(so.grand_total)}, status {so.status}"
    passed = (so.docstatus == 1 and so.grand_total == 500 and so.status == "To Deliver and Bill")

    print(f"[INDICATOR] {'PASS ✅' if passed else 'FAIL ❌'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"
