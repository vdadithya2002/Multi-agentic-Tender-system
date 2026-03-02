import type { Tender } from "../types";

interface Props {
  tender: Tender;
  onAnalyze: (id: string) => void;
  onSubmit: (id: string) => void;
}

export default function TenderCard({ tender, onAnalyze, onSubmit }: Props) {
  return (
    <div style={{ border: "1px solid #ddd", padding: 16, marginBottom: 12 }}>
      <h4>{tender.title}</h4>
      <p><b>Department:</b> {tender.department}</p>
      <p><b>Category:</b> {tender.category}</p>

      <button onClick={() => onAnalyze(tender.tender_id)}>
        Analyze Tender
      </button>

      <button style={{ marginLeft: 10 }} onClick={() => onSubmit(tender.tender_id)}>
        Go for this Tender
      </button>
    </div>
  );
}
