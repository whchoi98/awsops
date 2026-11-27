# App Module — Pages & API Routes

## Pages (40개)

### Overview (5)
- `page.tsx` — 대시보드 홈 (20 StatsCards, Cost 가용성 감지, 인벤토리 스냅샷, 캐시 워머 상태)
- `ai/page.tsx` — AI 어시스턴트 (실시간 Bedrock 스트리밍, 멀티 라우트, 도구 사용 표시, 사용자별 대화 이력)
- `agentcore/page.tsx` — AgentCore 대시보드 (Runtime/Gateway/Tools 상태, 호출 통계, 대화 이력 검색)
- `bedrock/page.tsx` — Bedrock 모니터링 (모델별 사용량, 토큰 비용, Account vs AWSops 비교)
- `accounts/page.tsx` — 계정 관리 (추가/삭제/테스트, admin 전용)

### Compute (6)
- `ec2/`, `lambda/`, `ecs/`, `ecr/`, `k8s/`, `k8s/explorer/`

### EKS Sub-pages (4)
- `k8s/pods/`, `k8s/nodes/`, `k8s/deployments/`, `k8s/services/`

### Network & CDN (4)
- `vpc/`, `cloudfront-cdn/`, `waf/`, `topology/`

### Storage & DB (7)
- `ebs/`, `s3/`, `rds/`, `dynamodb/`, `elasticache/`, `opensearch/`, `msk/`

### Datasources (2)
- `datasources/` — 외부 데이터소스 관리 (CRUD, 연결 테스트, 인증, Allowed Networks)
- `datasources/explore/` — 데이터소스 쿼리 탐색기 (직접 쿼리, AI 쿼리 생성, 차트)

### Diagnosis (2)
- `ai-diagnosis/` — 종합 진단 (15섹션 AI 분석, PPTX/DOCX/PDF 다운로드)
- `ai-diagnosis/report/` — 인쇄용 리포트 (Print-to-PDF, A4)

### Monitoring & Cost (8)
- `monitoring/`, `bedrock/`, `cloudwatch/`, `cloudtrail/`, `cost/`, `inventory/`, `container-cost/`, `eks-container-cost/`

### Security (3)
- `iam/`, `security/`, `compliance/`

## API Routes (16개)

| API | Description |
|-----|------------|
| `api/ai/route.ts` | AI 라우팅 (11 routes, 멀티 라우트, SSE, 도구 추론, 토큰 추적) |
| `api/steampipe/route.ts` | Steampipe 쿼리 + Cost 가용성 + 인벤토리 |
| `api/auth/route.ts` | 로그아웃 (HttpOnly 쿠키 서버 사이드 삭제) |
| `api/msk/route.ts` | MSK 브로커 노드 + CloudWatch 메트릭 |
| `api/rds/route.ts` | RDS CloudWatch 메트릭 |
| `api/elasticache/route.ts` | ElastiCache CloudWatch 메트릭 |
| `api/opensearch/route.ts` | OpenSearch CloudWatch 메트릭 |
| `api/agentcore/route.ts` | AgentCore Runtime/Gateway 상태 |
| `api/code/route.ts` | 코드 인터프리터 |
| `api/benchmark/route.ts` | CIS 컴플라이언스 벤치마크 |
| `api/container-cost/route.ts` | ECS 컨테이너 비용 |
| `api/eks-container-cost/route.ts` | EKS 컨테이너 비용 |
| `api/bedrock-metrics/route.ts` | Bedrock 모델 사용량 메트릭 |
| `api/datasources/route.ts` | 외부 데이터소스 CRUD + 쿼리 + AI 쿼리 생성 |
| `api/k8s/route.ts` | EKS kubeconfig 등록 |
| `api/report/route.ts` | AI 종합 진단 리포트 + S3 + 스케줄링 |
