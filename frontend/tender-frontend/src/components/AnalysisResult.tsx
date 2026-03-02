import type { StrategyText } from "../types";

interface Props {
  analysis: StrategyText | null;
}

export default function AnalysisResult({ analysis }: Props) {
  if (!analysis) return null;

  return (
    <div style={{ marginTop: 20 }}>
      <h3>🧠 Tender Analysis</h3>
      <p>{analysis.decision}</p>
      <p>{analysis.risk}</p>
      <p>{analysis.emd}</p>
      <p>{analysis.pricing}</p>
      <pre>{analysis.advantages}</pre>
      <p><b>Final Recommendation:</b> {analysis.recommendation}</p>
    </div>
  );
}
