import type { MsmeProfile as MsmeProfileType } from "../types";

interface Props {
  profile: MsmeProfileType;
}

export default function MsmeProfile({ profile }: Props) {
  return (
    <div style={{ border: "1px solid #ccc", padding: 16 }}>
      <h3>🏭 MSME Profile</h3>
      <p><b>Sector:</b> {profile.sector}</p>
      <p><b>Products:</b> {profile.products.join(", ")}</p>
      <p><b>Local Content:</b> {profile.local_content_percent}%</p>
      <p><b>Class:</b> {profile.local_supplier_class}</p>
    </div>
  );
}
