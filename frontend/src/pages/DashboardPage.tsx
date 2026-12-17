import React, { useEffect, useState } from "react";
import { Cpu, GraduationCap, ShieldCheck } from "lucide-react";
import { ControlRail } from "../components/ControlRail";
import { ClassificationViewport } from "../components/ClassificationViewport";
import { TelemetryRail } from "../components/TelemetryRail";
import {
  classifyAbstract,
  classifyCsvFile,
  clearHistoryApi,
  fetchHealth,
  fetchHistory,
  fetchMetrics,
  fetchPresets,
} from "../services/apiClient";
import type {
  ClassifyResponse,
  HealthResponse,
  MetricsPayload,
  SamplePreset,
} from "../types/api";

export const DashboardPage: React.FC = () => {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [metrics, setMetrics] = useState<MetricsPayload | null>(null);
  const [presets, setPresets] = useState<SamplePreset[]>([]);
  const [history, setHistory] = useState<ClassifyResponse[]>([]);

  const [title, setTitle] = useState("");
  const [abstractText, setAbstractText] = useState("");
  const [topK, setTopK] = useState(3);
  const [confidenceThreshold, setConfidenceThreshold] = useState(0.4);

  const [latest, setLatest] = useState<ClassifyResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    Promise.all([fetchHealth(), fetchMetrics(), fetchPresets(), fetchHistory()])
      .then(([h, m, p, hist]) => {
        setHealth(h);
        setMetrics(m);
        setPresets(p.presets);
        setHistory(hist.items);
        if (hist.items.length > 0) setLatest(hist.items[0]);
      })
      .catch((err) => setError(err instanceof Error ? err.message : "Failed to initialize studio"));
  }, []);

  const handleClassify = async (t = title, a = abstractText) => {
    setError(null);
    setLoading(true);
    try {
      const res = await classifyAbstract({
        title: t,
        abstract: a,
        top_k: topK,
        confidence_threshold: confidenceThreshold,
      });
      setLatest(res);
      setHistory((prev) => [res, ...prev].slice(0, 200));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Classification failed");
    } finally {
      setLoading(false);
    }
  };

  const handleSelectPreset = (p: SamplePreset) => {
    setTitle(p.title);
    setAbstractText(p.abstract);
    void handleClassify(p.title, p.abstract);
  };

  const handleUploadCsv = async (file: File) => {
    setError(null);
    setLoading(true);
    try {
      const batch = await classifyCsvFile(file, topK, confidenceThreshold);
      if (batch.results.length > 0) {
        setLatest(batch.results[0]);
        setHistory((prev) => [...batch.results.slice().reverse(), ...prev].slice(0, 200));
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "CSV batch routing failed");
    } finally {
      setLoading(false);
    }
  };

  const handleClearHistory = async () => {
    await clearHistoryApi();
    setHistory([]);
    setLatest(null);
  };

  const testM = metrics?.test_metrics?.test_metrics;
  const cpuMs = metrics?.onnx_validation?.median_ms_cpu;

  return (
    <div className="studio-shell">
      <header className="topbar">
        <div className="brand">
          <div className="brand-icon">
            <GraduationCap size={18} />
          </div>
          <div>
            <h1>Lecture Topic Classifier Studio</h1>
            <span className="brand-sub">DAY 64 · TF-IDF + SVD + PyTorch MLP (ONNX CPU)</span>
          </div>
        </div>

        <div className="top-stats">
          <span>
            TEST MACRO-F1 <strong className="green">{testM ? testM.macro_f1.toFixed(4) : "0.6184"}</strong>
          </span>
          <span>
            TOP-3 ACC <strong className="cyan">{testM ? `${(testM.top3_acc * 100).toFixed(1)}%` : "95.6%"}</strong>
          </span>
          <span>
            ONNX CPU <strong className="cyan">{cpuMs !== undefined ? `${cpuMs.toFixed(2)} ms` : "0.03 ms"}</strong>
          </span>
          <span className="privacy-tag">
            <ShieldCheck size={14} /> Zero Disk Retention
          </span>
        </div>

        <div className="top-badges">
          <span className="chip">
            <Cpu size={13} /> ONNX Opset 17
          </span>
          <span className={`chip ${health?.model_ready ? "chip-ready" : ""}`}>
            <span className="dot" /> {health?.model_ready ? "ONNX READY" : "LOADING"}
          </span>
        </div>
      </header>

      <div className="workbench-grid">
        <ControlRail
          title={title}
          abstractText={abstractText}
          topK={topK}
          confidenceThreshold={confidenceThreshold}
          presets={presets}
          loading={loading}
          onTitleChange={setTitle}
          onAbstractChange={setAbstractText}
          onTopKChange={setTopK}
          onThresholdChange={setConfidenceThreshold}
          onSelectPreset={handleSelectPreset}
          onSubmit={() => void handleClassify()}
          onReset={() => {
            setTitle("");
            setAbstractText("");
            setError(null);
          }}
          onUploadCsv={(f) => void handleUploadCsv(f)}
        />

        <ClassificationViewport result={latest} error={error} />

        <TelemetryRail
          latest={latest}
          history={history}
          metrics={metrics}
          onSelectHistory={(item) => setLatest(item)}
          onClearHistory={() => void handleClearHistory()}
        />
      </div>
    </div>
  );
};
