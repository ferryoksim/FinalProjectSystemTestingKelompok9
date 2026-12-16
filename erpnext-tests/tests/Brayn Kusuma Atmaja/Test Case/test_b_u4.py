import pytest


def mark_opportunity_lost(opportunity: dict, lost_reasons: list) -> dict:
    if not lost_reasons:
        raise ValueError("Please select at least one Lost Reason")
    opportunity["status"] = "Lost"
    opportunity["lost_reasons"] = lost_reasons
    return opportunity


def test_tc_b_u4_mark_opportunity_as_lost():
    print("\n[STEP 1] Menguji negative case: mengubah status Opportunity menjadi Lost dengan Lost Reason kosong")
    opp_empty = {"name": "CRM-OPP-001", "status": "Open"}
    with pytest.raises(ValueError) as exc_info:
        mark_opportunity_lost(opp_empty, [])

    assert str(exc_info.value) == "Please select at least one Lost Reason"
    print(f"[STEP 2] Penolakan terverifikasi: '{exc_info.value}'")

    print("[STEP 3] Menguji positive control: mengisi Lost Reason ['Price too high']")
    opp_valid = {"name": "CRM-OPP-001", "status": "Open"}
    updated_opp = mark_opportunity_lost(opp_valid, ["Price too high"])
    assert updated_opp["status"] == "Lost"

    print(f"[INDICATOR] PASS | Expected: Empty rejected with 'Please select at least one Lost Reason' | Actual: Rejected with '{exc_info.value}' & valid status {updated_opp['status']}")