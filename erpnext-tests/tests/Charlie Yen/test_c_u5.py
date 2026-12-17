class WorkOrder:
    def __init__(self, production_item: str, qty: float):
        self.production_item = production_item
        self.qty = qty
        self.produced_qty = 0.0
        self.status = "In Process"

    def complete_manufacturing(self, manufactured_qty: float):
        assert manufactured_qty == self.qty, "Qty produksi belum mencapai target Work Order"
        self.produced_qty = manufactured_qty
        self.status = "Completed"


def test_complete_work_order():
    print("\n[STEP 1] Work Order FG-Item (target qty=5) sedang berstatus In Process")
    wo = WorkOrder(production_item="FG-Item", qty=5)

    print("[STEP 2] Menyelesaikan manufaktur sebanyak qty = 5")
    wo.complete_manufacturing(manufactured_qty=5)

    expected = "produced_qty=5, status=Completed"
    actual = f"produced_qty={int(wo.produced_qty)}, status={wo.status}"
    passed = (wo.produced_qty == 5 and wo.status == "Completed")

    print(f"[INDICATOR] {'PASS' if passed else 'FAIL'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"