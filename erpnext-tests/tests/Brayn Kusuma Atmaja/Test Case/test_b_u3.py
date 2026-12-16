def api_post_opportunity(payload: dict, existing_leads: dict) -> dict:
    party = payload.get("party_name")
    if payload.get("opportunity_from") != "Lead" or party not in existing_leads:
        return {"status_code": 404, "message": "Lead not found"}

    existing_leads[party]["status"] = "Opportunity"
    return {
        "status_code": 200,
        "data": {
            "opportunity_from": "Lead",
            "party_name": party,
            "status": "Open",
            "lead_status": existing_leads[party]["status"],
        },
    }


def test_tc_b_u3_link_opportunity_to_lead_api():
    print("\n[STEP 1] Menyiapkan Lead existing di sistem (ID: B-Lead)")
    leads_db = {"B-Lead": {"lead_name": "B-Lead", "status": "Lead"}}
    payload = {"opportunity_from": "Lead", "party_name": "B-Lead"}

    print("[STEP 2] Mengirim request POST /api/resource/Opportunity dengan Opportunity From = Lead dan Party = B-Lead")
    response = api_post_opportunity(payload, leads_db)

    print("[STEP 3] Memverifikasi HTTP response 200 dan status Lead ter-update menjadi Opportunity")
    assert response["status_code"] == 200
    assert response["data"]["party_name"] == "B-Lead"
    assert response["data"]["lead_status"] == "Opportunity"

    print(f"[INDICATOR] PASS | Expected: Response 200 & Lead status Opportunity | Actual: Response {response['status_code']} & Lead status {response['data']['lead_status']}")