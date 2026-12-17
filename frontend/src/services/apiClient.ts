import type {
  ClassifyResponse,
  HealthResponse,
  MetricsPayload,
  SamplePreset,
} from "../types/api";

async function parseJson<T>(res: Response): Promise<T> {
  if (!res.ok) {
    let detail = `HTTP ${res.status}`;
    try {
      const err = await res.json();
      if (err?.detail) detail = String(err.detail);
    } catch {
      // ignore non-json error body
    }
    throw new Error(detail);
  }
  return (await res.json()) as T;
}

export async function fetchHealth(): Promise<HealthResponse> {
  return parseJson<HealthResponse>(await fetch("/api/health"));
}

export async function fetchMetrics(): Promise<MetricsPayload> {
  return parseJson<MetricsPayload>(await fetch("/api/metrics"));
}

export async function fetchPresets(): Promise<{ presets: SamplePreset[] }> {
  return parseJson<{ presets: SamplePreset[] }>(await fetch("/api/presets"));
}

export async function fetchHistory(): Promise<{ count: number; items: ClassifyResponse[] }> {
  return parseJson<{ count: number; items: ClassifyResponse[] }>(await fetch("/api/history"));
}

export async function clearHistoryApi(): Promise<void> {
  const res = await fetch("/api/history", { method: "DELETE" });
  if (!res.ok) throw new Error("Failed to clear history");
}

export async function classifyAbstract(payload: {
  title: string;
  abstract: string;
  top_k: number;
  confidence_threshold: number;
}): Promise<ClassifyResponse> {
  const res = await fetch("/api/classify", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return parseJson<ClassifyResponse>(res);
}

export async function classifyCsvFile(
  file: File,
  topK: number,
  confidenceThreshold: number
): Promise<{ count: number; results: ClassifyResponse[] }> {
  const form = new FormData();
  form.append("file", file);
  form.append("top_k", String(topK));
  form.append("confidence_threshold", String(confidenceThreshold));
  const res = await fetch("/api/classify/csv", {
    method: "POST",
    body: form,
  });
  return parseJson<{ count: number; results: ClassifyResponse[] }>(res);
}
