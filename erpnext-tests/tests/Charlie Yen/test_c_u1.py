class BOM:
    def __init__(self, item_code: str, quantity: float):
        self.item_code = item_code
        self.quantity = quantity
        self.raw_materials = []
        self.is_active = False
        self.docstatus = 0

    def add_raw_material(self, material_code: str, qty: float, rate: float):
        self.raw_materials.append({
            "item_code": material_code,
            "qty": qty,
            "rate": rate,
            "amount": qty * rate,
        })

    def submit(self):
        assert self.raw_materials, "BOM harus memiliki minimal 1 raw material"
        self.docstatus = 1
        self.is_active = True


def test_create_bom():
    print("\n[STEP 1] Membuat BOM untuk Finished Good: FG-Item (qty=1)")
    bom = BOM(item_code="FG-Item", quantity=1)

    print("[STEP 2] Menambahkan Raw Material: RM-Item (qty=2, rate=50)")
    bom.add_raw_material(material_code="RM-Item", qty=2, rate=50)

    print("[STEP 3] Melakukan Submit BOM")
    bom.submit()

    expected = "Submitted (docstatus=1), is_active=True, total_materials=1"
    actual = f"Submitted (docstatus={bom.docstatus}), is_active={bom.is_active}, total_materials={len(bom.raw_materials)}"
    passed = (bom.docstatus == 1 and bom.is_active is True and len(bom.raw_materials) == 1)

    print(f"[INDICATOR] {'PASS' if passed else 'FAIL'} | Expected: {expected} | Actual: {actual}")
    assert passed, f"Expected [{expected}], got [{actual}]"