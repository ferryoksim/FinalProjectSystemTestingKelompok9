class WorkOrder:
    def __init__(self, production_item: str, bom_no: str, qty: float):
        self.production_item = production_item
        self.bom_no = bom_no
        self.qty = qty
        self.docstatus = 0
        self.status = "Draft"

    def submit(self):
        assert self.qty > 0, "Qty produksi harus lebih dari 0"
        assert self.bom_no, "BOM wajib diisi"
        self.docstatus = 1
        self.status = "Not Started"


def test_create_work_order():
    print("\n[STEP 1] Membuat Work Order dari BOM-FG-Item-001 untuk FG-Item (qty=5)")
    wo = WorkOrder(production_item="FG-Item", bom_no="BOM-FG-Item-001", qty=5)

    print("[STEP 2] Melakukan Submit Work Order")
    wo.submit()

    expected = "Submitted (docstatus=1), qty=5, status=Not Started"
    actual = f"Submitted (docstatus={wo.docstatus}), qty={int(wo.qty)}, status={wo.status}"
    passed = (wo.docstatus == 1 and wo.qty == 5 and wo.status == "Not Started")

    print(f"[INDICATOR] {'PASS' if passed else 'FAIL'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"