def create_lead(first_name: str, email: str, company: str) -> dict:
    if not first_name or not email:
        raise ValueError("First Name and Email are mandatory")
    return {
        "doctype": "Lead",
        "lead_name": first_name,
        "email_id": email,
        "company_name": company,
        "status": "Lead",
    }


def test_tc_b_u1_create_lead():
    print("\n[STEP 1] Menyiapkan data input Lead (First name: B-Lead, Email: blead@example.com, Company: B-Corp)")
    lead = create_lead("B-Lead", "blead@example.com", "B-Corp")

    print("[STEP 2] Memverifikasi data Lead tersimpan dan status awal = Lead")
    assert lead["lead_name"] == "B-Lead"
    assert lead["email_id"] == "blead@example.com"
    assert lead["company_name"] == "B-Corp"
    assert lead["status"] == "Lead"

    print(f"[INDICATOR] PASS | Expected: Lead saved with status Lead | Actual: Lead {lead['lead_name']} saved with status {lead['status']}")