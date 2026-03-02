// MSME Profile
export interface MsmeProfile {
  udyam_registered: boolean;
  sector: string;
  products: string[];
  local_content_percent: number;
  local_supplier_class: string;
  documents: Record<string, string>;
}

// Tender
export interface Tender {
  tender_id: string;
  title: string;
  department: string;
  category: string;
  description?: string;
}

// Strategy Text (formatted)
export interface StrategyText {
  decision: string;
  risk: string;
  emd: string;
  pricing: string;
  advantages: string;
  recommendation: string;
}

// Compliance Text (formatted)
export interface ComplianceText {
  submission_type: string;
  fee_cover: string;
  technical_cover: string;
  financial_cover: string;
  common_mistakes: string;
  final_notes: string;
}

// Submission Response
export interface SubmissionResult {
  status: string;
  strategy: StrategyText;
  compliance: ComplianceText;
  submission_package: {
    zip_path: string;
    missing_documents: string[];
    notes: string;
  };
}
