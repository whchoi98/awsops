import { defineConfig, globalIgnores } from 'eslint/config';
import nextVitals from 'eslint-config-next/core-web-vitals';
import nextTs from 'eslint-config-next/typescript';

export default defineConfig([
  ...nextVitals,
  ...nextTs,
  {
    rules: {
      '@typescript-eslint/no-explicit-any': 'off',
      '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_', varsIgnorePattern: '^_' }],
      // New in eslint-config-next 16; off to keep the rule set this app was written against
      '@next/next/no-location-assign-relative-destination': 'off',
      'react-hooks/immutability': 'off',
      'react-hooks/refs': 'off',
      'react-hooks/set-state-in-effect': 'off',
      'react-hooks/set-state-in-render': 'off',
    },
  },
  // `next lint` only covered src/; keep the same scope
  globalIgnores(['.next/**', 'next-env.d.ts', 'infra-cdk/**', 'web/**', 'tools/**', 'scripts/**', 'powerpipe/**', 'tests/**']),
]);
