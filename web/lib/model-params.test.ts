import { describe, it, expect } from 'vitest';
import { effortFields, noThinkingFields } from './model-params';

describe('model-params', () => {
  it('sends effort to Claude 5.x only', () => {
    for (const id of ['global.anthropic.claude-sonnet-5-6', 'global.anthropic.claude-haiku-5-5', 'global.anthropic.claude-sonnet-5']) {
      expect(effortFields(id, 'low')).toEqual({ output_config: { effort: 'low' } });
    }
    expect(effortFields('global.anthropic.claude-haiku-4-5-20251001-v1:0', 'low')).toBeUndefined();
    expect(effortFields('global.anthropic.claude-sonnet-4-6', 'low')).toBeUndefined();
  });

  it('disables reasoning on Haiku 5.x only', () => {
    expect(noThinkingFields('global.anthropic.claude-haiku-5-5')).toEqual({ thinking: { type: 'disabled' } });
    expect(noThinkingFields('global.anthropic.claude-sonnet-5-6')).toBeUndefined();
    expect(noThinkingFields('global.anthropic.claude-haiku-4-5-20251001-v1:0')).toBeUndefined();
  });
});
