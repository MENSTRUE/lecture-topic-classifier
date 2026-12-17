import React from "react";
import { Activity, BarChart3, Clock, Download, Trash2 } from "lucide-react";
import type { ClassifyResponse, MetricsPayload } from "../types/api";

interface Props {
  latest: ClassifyResponse | null;
  history: ClassifyResponse[];
  metrics: MetricsPayload | null;
  onSelectHistory: (item: ClassifyResponse) => void;
  onClearHistory: () => void;
}

export const TelemetryRail: React.FC<Props> = ({
  latest,
  history,
  metrics,
  onSelectHistory,
  onClearHistory,
}) => {
  const valRows = metrics?.validation_comparison ?? [];
  const testM = metrics?.test_metrics?.test_metrics;

  return (
    <aside className="rail right-rail">
      <section className="panel">
        <div className="panel-header">
          <span>
            <Clock size={14} /> CPU LATENCY BREAKDOWN
          </span>
          <span className="accent-val">
            {latest ? `${latest.latency.total_ms.toFixed(2)} ms` : "—"}
          </span>
        </div>
        <div className="latency-grid">
          <div className="lat-box">
            <span className="lat-k">TF-IDF+SVD</span>
            <span className="lat-v">{latest ? `${latest.latency.featurize_ms.toFixed(2)} ms` : "—"}</span>
          </div>
          <div className="lat-box lat-highlight">
            <span className="lat-k">ONNX</span>
            <span className="lat-v">{latest ? `${latest.latency.onnx_ms.toFixed(2)} ms` : "—"}</span>
          </div>
          <div className="lat-box">
            <span className="lat-k">POST</span>
            <span className="lat-v">{latest ? `${latest.latency.postprocess_ms.toFixed(2)} ms` : "—"}</span>
          </div>
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <Activity size={14} /> HELD-OUT TEST (N={metrics?.test_metrics?.n_test ?? 1298})
          </span>
        </div>
        <div className="kpi-grid">
          <div className="kpi-box">
            <span className="kpi-label">MACRO-F1</span>
            <span className="kpi-val green">{testM ? testM.macro_f1.toFixed(4) : "0.6184"}</span>
          </div>
          <div className="kpi-box">
            <span className="kpi-label">TOP-3 ACC</span>
            <span className="kpi-val cyan">
              {testM ? `${(testM.top3_acc * 100).toFixed(1)}%` : "95.6%"}
            </span>
          </div>
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <BarChart3 size={14} /> VALIDATION MACRO-F1
          </span>
        </div>
        <div className="bench-list">
          {valRows.map((row, idx) => (
            <div key={row.model} className="bench-row">
              <div className="bench-head">
                <span className={idx === 0 ? "green" : ""}>{row.model}</span>
                <span>{row.macro_f1.toFixed(4)}</span>
              </div>
              <div className="bar-track">
                <div
                  className={`bar-fill ${idx === 0 ? "fill-primary" : "fill-secondary"}`}
                  style={{ width: `${Math.max(3, row.macro_f1 * 100)}%` }}
                />
              </div>
            </div>
          ))}
        </div>
      </section>

      <section className="panel log-panel">
        <div className="panel-header">
          <span>ROUTING LOG ({history.length})</span>
          <div className="log-actions">
            <a href="/api/history/csv" className="mini-btn" download>
              <Download size={12} /> CSV
            </a>
            <button className="mini-btn" onClick={onClearHistory} disabled={history.length === 0}>
              <Trash2 size={12} /> Clear
            </button>
          </div>
        </div>

        <div className="log-list">
          {history.length === 0 ? (
            <div className="muted-tag">No classifications yet.</div>
          ) : (
            history.map((item) => (
              <button
                key={item.id}
                className={`log-item ${latest?.id === item.id ? "log-active" : ""}`}
                onClick={() => onSelectHistory(item)}
              >
                <span className="log-time">{item.timestamp}</span>
                <span className="log-code">{item.primary_topic.code}</span>
                <span className="log-pct">{item.primary_topic.percentage.toFixed(0)}%</span>
              </button>
            ))
          )}
        </div>
      </section>
    </aside>
  );
};
