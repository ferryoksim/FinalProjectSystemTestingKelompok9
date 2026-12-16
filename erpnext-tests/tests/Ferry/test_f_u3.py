class SalesInvoice:
    def __init__(self, customer: str):
        self.customer = customer
        self.items = []
        self.grand_total = 0.0

    def add_item(self, item_code: str, qty: float, rate: float):
        amount = qty * rate
        self.items.append({"item_code": item_code, "qty": qty, "rate": rate, "amount": amount})
        self.grand_total = sum(i["amount"] for i in self.items)


def test_tc_f_u3_calculate_sales_invoice_total():
    print("\n[STEP 1] Membuat draft Sales Invoice untuk F-Customer")
    si = SalesInvoice(customer="F-Customer")

    print("[STEP 2] Input F-Item dengan qty=3 dan rate=150")
    si.add_item(item_code="F-Item", qty=3, rate=150)

    expected = "Grand total is 450"
    actual = f"Grand total is {int(si.grand_total)}"
    passed = (si.grand_total == 450)

    print(f"[INDICATOR] {'PASS ✅' if passed else 'FAIL ❌'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"