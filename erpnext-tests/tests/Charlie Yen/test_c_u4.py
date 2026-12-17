class WarehouseLedger:
    def __init__(self):
        self.stock = {}

    def set_stock(self, item_code: str, qty: float):
        self.stock[item_code] = qty

    def add_stock(self, item_code: str, qty: float):
        self.stock[item_code] = self.stock.get(item_code, 0.0) + qty

    def get_balance(self, item_code: str) -> float:
        return self.stock.get(item_code, 0.0)


def test_check_finished_good_stock():
    print("\n[STEP 1] Set stok awal FG-Item di Finished Goods Warehouse = 10")
    ledger = WarehouseLedger()
    ledger.set_stock("FG-Item", 10)

    print("[STEP 2] Menambahkan hasil produksi FG-Item sebanyak qty = 5")
    ledger.add_stock("FG-Item", 5)

    balance = ledger.get_balance("FG-Item")
    expected = "Finished good stock is 15"
    actual = f"Finished good stock is {int(balance)}"
    passed = (balance == 15)

    print(f"[INDICATOR] {'PASS' if passed else 'FAIL'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"