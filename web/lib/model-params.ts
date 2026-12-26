// Request fields that only the Claude 5.x models accept. Every model id in the web app can be
// overridden by env, so a call may still go to an older model that rejects these fields.
// Sampling parameters (temperature/topP/topK) are never sent: Claude 5.x returns 400 for them.

export type Effort = 'low' | 'medium' | 'high';

/** `output_config.effort` for Claude 5.x, nothing for older models. */
export function effortFields(modelId: string, effort: Effort): { output_config: { effort: Effort } } | undefined {
  return /claude-(sonnet|haiku|opus)-5/.test(modelId) ? { output_config: { effort } } : undefined;
}

/** Turn reasoning off for latency-bound calls. Haiku 5.x only: Sonnet 5.6 rejects `disabled`. */
export function noThinkingFields(modelId: string): { thinking: { type: 'disabled' } } | undefined {
  return /claude-haiku-5/.test(modelId) ? { thinking: { type: 'disabled' } } : undefined;
}
