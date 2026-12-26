/** @type {import('next').NextConfig} */
const nextConfig = {
  basePath: '/awsops',
  env: {
    NEXT_PUBLIC_DOCS_URL: process.env.NEXT_PUBLIC_DOCS_URL || 'https://whchoi98.github.io/awsops',
  },
  turbopack: {
    rules: {
      // CLAUDE.md docs live alongside code under src/; dynamic imports like
      // `@/lib/collectors/${route}` make the bundler scan the whole directory,
      // so .md files must be treated as plain text, not parsed as modules.
      '*.md': { type: 'raw' },
    },
  },
};

export default nextConfig;
