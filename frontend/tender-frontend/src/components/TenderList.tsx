import type { Tender } from "../types";
import TenderCard from "./TenderCard";

interface Props {
    tenders: Tender[] | unknown;
    onAnalyze: (tenderid: string) => void;
    onSubmit: (tenderid: string) => void;
}

export default function TenderList({ tenders, onAnalyze, onSubmit }: Props) {
  if (!Array.isArray(tenders)) {
    return <p>No tenders available</p>;
  }

  return (
    <div>
      <h3>📑 Available Tenders</h3>
      {tenders.map(t => (
        <TenderCard
          key={t.tender_id}
          tender={t}
          onAnalyze={onAnalyze}
          onSubmit={onSubmit}
        />
      ))}
    </div>
  );
}