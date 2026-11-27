# Lib Module — Core Libraries

## Key Files
- `steampipe.ts` — pg Pool + batchQuery + cache + Cost probe + buildSearchPath + runCostQueriesPerAccount
- `queries/*.ts` — 25개 SQL 쿼리 파일
- `app-config.ts` — 앱 설정 (costEnabled, agentRuntimeArn, accounts[], customerLogo, adminEmails)
- `cache-warmer.ts` — 백그라운드 캐시 프리워밍 (대시보드 23 + 모니터링 10 쿼리, 4분 주기, lazy-init)
- `resource-inventory.ts` — 리소스 인벤토리 스냅샷 (data/inventory/, 추가 쿼리 0건)
- `cost-snapshot.ts` — Cost 데이터 스냅샷 폴백 (data/cost/)
- `agentcore-stats.ts` — AgentCore 호출 통계 + 모델별 토큰 사용량 추적
- `agentcore-memory.ts` — 대화 이력 저장/검색 (사용자별 분리, data/memory/)
- `auth-utils.ts` — Cognito JWT에서 사용자 정보 추출
- `datasource-client.ts` — 외부 데이터소스 HTTP 클라이언트 (7종, SSRF 방지)
- `datasource-registry.ts` — 데이터소스 타입 레지스트리 (헬스체크, 쿼리 언어)
- `datasource-prompts.ts` — 데이터소스 AI 쿼리 생성 프롬프트
- `report-generator.ts` — 종합 진단 데이터 수집 오케스트레이터
- `report-prompts.ts` — 15섹션 진단 프롬프트 정의
- `report-docx.ts` — DOCX 리포트 생성 (A4, TOC, 마크다운 변환)
- `report-pptx.ts` — PPTX 리포트 생성 (WADD 스타일)
- `report-scheduler.ts` — 자동 진단 스케줄러 (weekly/biweekly/monthly)
- `eks-optimize-queries.ts` — EKS 리소스 최적화 (Prometheus + K8s + 비용 분석)

## Rules
- 모든 DB 접근: `runQuery()` 또는 `batchQuery()` 경유
- Steampipe CLI 사용 금지 — pg Pool이 660배 빠름
- Steampipe: `--database-listen network` (VPC Lambda :9193 접근)
- 쿼리 전 `information_schema.columns`로 컬럼명 확인
- JSONB 중첩 주의: MSK `provisioned`, OpenSearch `encryption_at_rest_options`, ElastiCache `cache_nodes`
- SQL에서 `$` 사용 금지, SCP 차단 컬럼 금지
