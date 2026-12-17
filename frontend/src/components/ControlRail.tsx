import React, { useRef } from "react";
import { BookOpen, FileSpreadsheet, Play, RotateCcw, Sliders, Sparkles } from "lucide-react";
import type { SamplePreset } from "../types/api";

interface Props {
  title: string;
  abstractText: string;
  topK: number;
  confidenceThreshold: number;
  presets: SamplePreset[];
  loading: boolean;
  onTitleChange: (v: string) => void;
  onAbstractChange: (v: string) => void;
  onTopKChange: (v: number) => void;
  onThresholdChange: (v: number) => void;
  onSelectPreset: (p: SamplePreset) => void;
  onSubmit: () => void;
  onReset: () => void;
  onUploadCsv: (file: File) => void;
}

export const ControlRail: React.FC<Props> = ({
  title,
  abstractText,
  topK,
  confidenceThreshold,
  presets,
  loading,
  onTitleChange,
  onAbstractChange,
  onTopKChange,
  onThresholdChange,
  onSelectPreset,
  onSubmit,
  onReset,
  onUploadCsv,
}) => {
  const fileRef = useRef<HTMLInputElement | null>(null);
  const wordCount = abstractText.trim() ? abstractText.trim().split(/\s+/).length : 0;

  return (
    <aside className="rail left-rail">
      <section className="panel">
        <div className="panel-header">
          <span>
            <BookOpen size={14} /> 1. LECTURE / PAPER INPUT
          </span>
          <span className="muted-tag">{wordCount} words</span>
        </div>

        <label className="field-label">Title (Optional)</label>
        <input
          className="text-input"
          type="text"
          placeholder="e.g., Attention Mechanisms for Neural Machine Translation"
          value={title}
          onChange={(e) => onTitleChange(e.target.value)}
        />

        <label className="field-label">Abstract / Lecture Notes *</label>
        <textarea
          className="textarea-input"
          rows={7}
          placeholder="Paste English academic abstract, lecture summary, or research notes (min 10 chars)..."
          value={abstractText}
          onChange={(e) => onAbstractChange(e.target.value)}
        />

        <div className="btn-row">
          <button
            className="btn-primary"
            disabled={loading || abstractText.trim().length < 10}
            onClick={onSubmit}
          >
            <Play size={15} /> {loading ? "Routing..." : "Classify Topic"}
          </button>
          <button className="btn-icon" title="Clear input" onClick={onReset}>
            <RotateCcw size={15} />
          </button>
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <Sparkles size={14} /> 2. QUICK ACADEMIC PRESETS
          </span>
        </div>
        <div className="preset-grid">
          {presets.map((p) => (
            <button
              key={p.id}
              className="preset-btn"
              onClick={() => onSelectPreset(p)}
              disabled={loading}
            >
              {p.label}
            </button>
          ))}
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <Sliders size={14} /> 3. ROUTING TUNING
          </span>
        </div>

        <div className="slider-row">
          <span>Min Confidence Guard</span>
          <span className="accent-val">{Math.round(confidenceThreshold * 100)}%</span>
        </div>
        <input
          type="range"
          min={20}
          max={85}
          step={5}
          value={Math.round(confidenceThreshold * 100)}
          onChange={(e) => onThresholdChange(Number(e.target.value) / 100)}
          className="range-slider"
        />

        <div className="slider-row" style={{ marginTop: 12 }}>
          <span>Top-K Suggestions</span>
          <select
            className="select-input"
            value={topK}
            onChange={(e) => onTopKChange(Number(e.target.value))}
          >
            <option value={3}>Top 3</option>
            <option value={5}>Top 5</option>
            <option value={12}>All 12</option>
          </select>
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <FileSpreadsheet size={14} /> 4. BATCH CSV ROUTING
          </span>
        </div>
        <input
          ref={fileRef}
          type="file"
          accept=".csv"
          style={{ display: "none" }}
          onChange={(e) => {
            const f = e.target.files?.[0];
            if (f) {
              onUploadCsv(f);
              e.target.value = "";
            }
          }}
        />
        <button className="upload-box" onClick={() => fileRef.current?.click()} disabled={loading}>
          <FileSpreadsheet size={18} />
          <span>Upload lecture CSV (title, abstract)</span>
        </button>
      </section>
    </aside>
  );
};
