class WorkOrder:
    def __init__(self, name: str, production_item: str, qty: float):
        self.name = name
        self.production_item = production_item
        self.qty = qty
        self.produced_qty = 0.0
        self.status = "Not Started"

    def start_production(self):
        self.status = "In Process"

    def get_status(self) -> str:
        return self.status


def test_read_work_order_status():
    print("\n[STEP 1] Inisialisasi Work Order WO-001 untuk FG-Item (qty=5)")
    wo = WorkOrder(name="WO-001", production_item="FG-Item", qty=5)
    initial_status = wo.get_status()

    print("[STEP 2] Memulai transfer material ke produksi dan membaca status terbaru")
    wo.start_production()
    current_status = wo.get_status()

    expected = "Initial status 'Not Started', updated status 'In Process'"
    actual = f"Initial status '{initial_status}', updated status '{current_status}'"
    passed = (initial_status == "Not Started" and current_status == "In Process")

    print(f"[INDICATOR] {'PASS' if passed else 'FAIL'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"