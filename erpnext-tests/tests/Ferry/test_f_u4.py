import pytest


class ValidationError(Exception):
    pass


class PaymentEntryValidator:
    def __init__(self, outstanding_amount: float):
        self.outstanding_amount = outstanding_amount

    def allocate_payment(self, paid_amount: float):
        if paid_amount > self.outstanding_amount:
            raise ValidationError("Allocated Amount cannot be greater than outstanding amount")
        return self.outstanding_amount - paid_amount


@pytest.mark.parametrize("payment_amount, is_valid", [
    (500, True),
    (250, True),
    (501, False),
    (600, False),
])
def test_tc_f_u4_reject_overpayment(payment_amount, is_valid):
    validator = PaymentEntryValidator(outstanding_amount=500)
    print(f"\n[STEP] Menguji alokasi pembayaran = {payment_amount} terhadap Outstanding = 500")

    if is_valid:
        remaining = validator.allocate_payment(payment_amount)
        expected = f"Payment {payment_amount} accepted"
        actual = f"Payment {payment_amount} accepted (remaining outstanding={int(remaining)})"
        print(f"[INDICATOR] PASS ✅ | Expected: {expected} | Actual: {actual}")
        assert remaining >= 0
    else:
        with pytest.raises(ValidationError) as exc_info:
            validator.allocate_payment(payment_amount)
        err_msg = str(exc_info.value)
        expected = "Rejected with 'Allocated Amount cannot be greater than outstanding amount'"
        actual = f"Rejected with '{err_msg}'"
        passed = ("Allocated Amount cannot be greater than outstanding amount" in err_msg)
        print(f"[INDICATOR] {'PASS ✅' if passed else 'FAIL ❌'} | Expected: {expected} | Actual: {actual}")
        assert passed
