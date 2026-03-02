import { useEffect, useState } from "react";
import { getTenders, analyzeTender, submitTender, saveMsmeProfile } from "../api/api";

import type {
  MsmeProfile as MsmeProfileType,
  Tender,
  StrategyText,
  SubmissionResult as SubmissionResultType
} from "../types";

import MsmeProfile from "../components/MsmeProfile";
import TenderList from "../components/TenderList";
import AnalysisResult from "../components/AnalysisResult";
import SubmissionResult from "../components/SubmissionResult";


export default function Dashboard() {
  const [tenders, setTenders] = useState<Tender[]>([]);
  const [analysis, setAnalysis] = useState<StrategyText | null>(null);
  const [submission, setSubmission] = useState<SubmissionResultType | null>(null);

  const msmeProfile: MsmeProfileType = {
    udyam_registered: true,
    sector: "Civil Works",
    products: ["Road Construction", "RMC"],
    local_content_percent: 65,
    local_supplier_class: "Class I",
    documents: {}
  };

    useEffect(() => {
    getTenders().then(res => {
      // Handle both array and object response
      setTenders(Array.isArray(res) ? res : res.tenders || []);
    });
  }, []);

  async function handleAnalyze(tenderId: string) {
    await saveMsmeProfile(msmeProfile);
    const res = await analyzeTender(tenderId, msmeProfile);
    setAnalysis(res.analysis);
    setSubmission(null);
  }

  async function handleSubmit(tenderId: string) {
    await saveMsmeProfile(msmeProfile);
    const res = await submitTender(tenderId, msmeProfile);
    setSubmission(res);
    setAnalysis(null);
  }

  return (
    <div style={{ padding: 20 }}>
      <h2>🇮🇳 India Tender Brain</h2>

      <MsmeProfile profile={msmeProfile} />

      <TenderList
        tenders={tenders}
        onAnalyze={handleAnalyze}
        onSubmit={handleSubmit}
      />

      <AnalysisResult analysis={analysis} />
      <SubmissionResult result={submission} />
    </div>
  );
}
