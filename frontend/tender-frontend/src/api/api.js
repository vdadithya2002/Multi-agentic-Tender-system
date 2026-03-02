const BASE_URL = "http://127.0.0.1:8000";

export async function saveMsmeProfile(msmeProfile) {
  const res = await fetch(`${BASE_URL}/msme/profile`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(msmeProfile),
  });
  if (!res.ok) {
    const text = await res.text();
    throw new Error("Save MSME profile failed: " + (text || res.status));
  }
  return res.json();
}

export async function getTenders() {
  const res = await fetch(`${BASE_URL}/tenders`);
  if (!res.ok) throw new Error("Failed to fetch tenders");
  return res.json();
}

export async function analyzeTender(tenderId, msmeProfile) {
  const res = await fetch(`${BASE_URL}/tenders/${tenderId}/analyze`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ msme_profile: msmeProfile }),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error("Analyze tender failed: " + (text || res.status));
  }

  return res.json();
}

export async function submitTender(tenderId, msmeProfile) {
  const res = await fetch(`${BASE_URL}/submission/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      tender_id: tenderId,
      msme_profile: msmeProfile,
    }),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error("Submit tender failed: " + (text || res.status));
  }

  return res.json();
}