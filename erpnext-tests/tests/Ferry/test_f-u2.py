class SalesOrder:
    def __init__(self, customer: str, qty: float, rate: float):
        self.customer = customer
        self.qty = qty
        self.grand_total = qty * rate
        self.docstatus = 1
        self.status = "To Deliver and Bill"


class DeliveryNote:
    def __init__(self, sales_order: SalesOrder, deliver_qty: float):
        self.sales_order = sales_order
        self.deliver_qty = deliver_qty
        self.docstatus = 0
        self.status = "Draft"

    def submit(self):
        assert self.deliver_qty <= self.sales_order.qty, "Qty pengiriman melebihi Sales Order"
        self.docstatus = 1
        self.status = "To Bill"
        self.sales_order.status = "To Bill"


def test_tc_f_u2_create_delivery_note():
    print("\n[STEP 1] Menyiapkan Sales Order aktif (F-Customer, F-Item, qty=5, rate=100)")
    so = SalesOrder(customer="F-Customer", qty=5, rate=100)

    print("[STEP 2] Membuat Delivery Note dari Sales Order dengan qty=5")
    dn = DeliveryNote(sales_order=so, deliver_qty=5)

    print("[STEP 3] Melakukan Submit Delivery Note")
    dn.submit()

    expected = "Submitted (docstatus=1), status To Bill"
    actual = f"Submitted (docstatus={dn.docstatus}), status {dn.status}"
    passed = (dn.docstatus == 1 and dn.status == "To Bill")

    print(f"[INDICATOR] {'PASS ✅' if passed else 'FAIL ❌'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"
