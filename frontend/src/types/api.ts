export interface TopicPrediction {
  code: string;
  name: string;
  group: string;
  description: string;
  probability: number;
  percentage: number;
}

export interface KeywordSignal {
  term: string;
  weight: number;
}

export interface LatencyBreakdown {
  featurize_ms: number;
  onnx_ms: number;
  postprocess_ms: number;
  total_ms: number;
}

export interface ClassifyResponse {
  id: string;
  timestamp: string;
  title: string;
  snippet: string;
  word_count: number;
  primary_topic: TopicPrediction;
  confidence: number;
  status: "confident" | "low_confidence";
  confidence_threshold: number;
  top_k: TopicPrediction[];
  all_probabilities: TopicPrediction[];
  top_keywords: KeywordSignal[];
  latency: LatencyBreakdown;
}

export interface SamplePreset {
  id: string;
  label: string;
  title: string;
  abstract: string;
}

export interface HealthResponse {
  status: "ok" | "degraded";
  model_ready: boolean;
  champion_model: string;
  num_classes: number;
  classes: string[];
  onnx_file: string;
  featurizer_file: string;
}

export interface ValidationRow {
  model: string;
  is_trainable: boolean;
  macro_f1: number;
  balanced_acc: number;
  accuracy: number;
  top3_acc: number;
}

export interface PerClassRow {
  topic: string;
  precision: number;
  recall: number;
  f1: number;
  support: number;
}

export interface MetricsPayload {
  dataset_audit?: {
    clean_unique_used?: number;
    exact_md5_duplicates_removed?: number;
    num_classes?: number;
  };
  validation_comparison: ValidationRow[];
  test_metrics?: {
    n_test?: number;
    champion_model?: string;
    test_metrics?: {
      macro_f1: number;
      balanced_acc: number;
      accuracy: number;
      top3_acc: number;
    };
  };
  per_class_metrics: PerClassRow[];
  onnx_validation?: {
    median_ms_cpu?: number;
    max_abs_diff?: number;
    passed?: boolean;
  };
}
