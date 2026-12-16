def create_opportunity_from_lead(lead: dict) -> tuple[dict, dict]:
    opportunity = {
        "doctype": "Opportunity",
        "opportunity_from": "Lead",
        "party_name": lead["lead_name"],
        "status": "Open",
    }
    lead["status"] = "Opportunity"
    return opportunity, lead


def test_tc_b_u2_create_opportunity_from_lead():
    print("\n[STEP 1] Menyiapkan data Lead aktif dari TC-B-U1 (B-Lead, status: Lead)")
    lead = {"lead_name": "B-Lead", "status": "Lead"}

    print("[STEP 2] Membuat Opportunity dari Lead (Opportunity From: Lead)")
    opp, updated_lead = create_opportunity_from_lead(lead)

    print("[STEP 3] Memverifikasi status Opportunity menjadi Open dan status Lead berubah menjadi Opportunity")
    assert opp["opportunity_from"] == "Lead"
    assert opp["party_name"] == "B-Lead"
    assert opp["status"] == "Open"
    assert updated_lead["status"] == "Opportunity"

    print(f"[INDICATOR] PASS | Expected: Opportunity Open & Lead status Opportunity | Actual: Opportunity {opp['status']} & Lead status {updated_lead['status']}")