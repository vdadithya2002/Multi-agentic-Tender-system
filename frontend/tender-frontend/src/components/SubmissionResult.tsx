import type { SubmissionResult as SubmissionResultType } from "../types";

interface Props {
  result: SubmissionResultType | null;
}

export default function SubmissionResult({ result }: Props) {
  if (!result) return null;

  return (
    <div style={{ marginTop: 20 }}>
      <h3>📦 Submission Ready</h3>

      <p><b>Status:</b> {result.status}</p>

      <h4>Compliance</h4>
      <p>{result.compliance.submission_type}</p>
      <pre>{result.compliance.fee_cover}</pre>
      <pre>{result.compliance.technical_cover}</pre>
      <pre>{result.compliance.financial_cover}</pre>

      <h4>📥 Download Package</h4>
      <p>{result.submission_package.notes}</p>
      <p>ZIP: {result.submission_package.zip_path}</p>
    </div>
  );
}
