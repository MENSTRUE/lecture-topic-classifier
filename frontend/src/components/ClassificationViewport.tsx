import React from "react";
import { AlertTriangle, CheckCircle2, Compass, Layers, Tag } from "lucide-react";
import type { ClassifyResponse } from "../types/api";

interface Props {
  result: ClassifyResponse | null;
  error: string | null;
}

export const ClassificationViewport: React.FC<Props> = ({ result, error }) => {
  return (
    <main className="center-stage">
      {error && (
        <div className="error-banner">
          <AlertTriangle size={16} />
          <span>{error}</span>
        </div>
      )}

      <section className="panel hero-panel">
        <div className="panel-header">
          <span>
            <Compass size={14} /> PRIMARY TOPIC ROUTING
          </span>
          {result && (
            <span
              className={`status-pill ${
                result.status === "confident" ? "pill-ok" : "pill-warn"
              }`}
            >
              {result.status === "confident" ? (
                <>
                  <CheckCircle2 size={13} /> CONFIDENT · {result.primary_topic.percentage.toFixed(1)}%
                </>
              ) : (
                <>
                  <AlertTriangle size={13} /> LOW CONFIDENCE · REVIEW
                </>
              )}
            </span>
          )}
        </div>

        {!result ? (
          <div className="empty-state">
            <Compass size={28} />
            <p>
              Paste an academic abstract or click a preset on the left to classify lecture topics
              across 12 arXiv categories via ONNX CPU.
            </p>
          </div>
        ) : (
          <div className="result-body">
            <div className="primary-card">
              <div className="primary-code">{result.primary_topic.code}</div>
              <div className="primary-info">
                <h2>{result.primary_topic.name}</h2>
                <p>{result.primary_topic.description}</p>
              </div>
              <div className="primary-score">{result.primary_topic.percentage.toFixed(1)}%</div>
            </div>

            <div className="topk-section">
              <div className="sub-label">TOP-{result.top_k.length} RECOMMENDED TOPICS</div>
              <div className="topk-grid">
                {result.top_k.map((t, idx) => (
                  <div key={t.code} className={`topk-card ${idx === 0 ? "topk-first" : ""}`}>
                    <div className="topk-head">
                      <span className="topk-rank">#{idx + 1}</span>
                      <span className="topk-code">{t.code}</span>
                      <span className="topk-pct">{t.percentage.toFixed(1)}%</span>
                    </div>
                    <div className="topk-name">{t.name}</div>
                    <div className="bar-track">
                      <div className="bar-fill" style={{ width: `${Math.max(2, t.percentage)}%` }} />
                    </div>
                  </div>
                ))}
              </div>
            </div>

            <div className="keywords-section">
              <div className="sub-label">
                <Tag size={12} /> TOP TF-IDF SIGNAL TERMS (TRAIN VOCABULARY)
              </div>
              <div className="keyword-chips">
                {result.top_keywords.length === 0 ? (
                  <span className="muted-tag">No in-vocabulary TF-IDF terms matched.</span>
                ) : (
                  result.top_keywords.map((kw) => (
                    <span key={kw.term} className="kw-chip">
                      {kw.term} <em>{kw.weight.toFixed(2)}</em>
                    </span>
                  ))
                )}
              </div>
            </div>
          </div>
        )}
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <Layers size={14} /> ALL 12-TOPIC SOFTMAX DISTRIBUTION
          </span>
          {result && <span className="muted-tag">{result.word_count} words analyzed</span>}
        </div>

        {!result ? (
          <div className="empty-compact">
            Run a classification to inspect probability scores across all 12 academic topics.
          </div>
        ) : (
          <div className="dist-list">
            {result.all_probabilities.map((t, i) => (
              <div key={t.code} className="dist-row">
                <div className="dist-label">
                  <span className="dist-code">{t.code}</span>
                  <span className="dist-name">{t.name}</span>
                </div>
                <div className="bar-track">
                  <div
                    className={`bar-fill ${i === 0 ? "fill-primary" : "fill-secondary"}`}
                    style={{ width: `${Math.max(1, t.percentage)}%` }}
                  />
                </div>
                <div className="dist-val">{t.percentage.toFixed(1)}%</div>
              </div>
            ))}
          </div>
        )}
      </section>
    </main>
  );
};
