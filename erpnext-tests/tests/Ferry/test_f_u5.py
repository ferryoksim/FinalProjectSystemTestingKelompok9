class StockLedger:
    def __init__(self, item_code: str, initial_stock: float):
        self.item_code = item_code
        self.stock_qty = initial_stock

    def process_delivery(self, deliver_qty: float):
        assert deliver_qty <= self.stock_qty, "Stok tidak mencukupi"
        self.stock_qty -= deliver_qty


def test_tc_f_u5_reduce_stock_on_delivery():
    print("\n[STEP 1] Set stok awal F-Item di gudang = 20")
    ledger = StockLedger(item_code="F-Item", initial_stock=20)

    print("[STEP 2] Memproses pengiriman barang (Delivery) sebanyak qty = 5")
    ledger.process_delivery(deliver_qty=5)

    expected = "Stock becomes 15"
    actual = f"Stock becomes {int(ledger.stock_qty)}"
    passed = (ledger.stock_qty == 15)

    print(f"[INDICATOR] {'PASS ✅' if passed else 'FAIL ❌'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"