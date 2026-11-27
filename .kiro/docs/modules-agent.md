# Agent Module — Strands Agent + Lambda

## Agent (`agent/`)
- `agent.py` — 메인 진입점: `payload.gateway` 파라미터로 동적 게이트웨이 선택
- `streamable_http_sigv4.py` — AWS SigV4 서명 MCP StreamableHTTP
- `Dockerfile` — Python 3.11-slim, arm64, port 8080
- `requirements.txt` — strands-agents, boto3, bedrock-agentcore, psycopg2-binary

## 8 Gateways (125 MCP Tools)

| Gateway | Tools | Lambda Sources |
|---------|-------|----------------|
| Network | 17 | network_mcp.py, reachability.py, flowmonitor.py |
| Container | 24 | aws_eks_mcp.py, aws_ecs_mcp.py, aws_istio_mcp.py |
| IaC | 12 | aws_iac_mcp.py, aws_terraform_mcp.py |
| Data | 24 | aws_dynamodb_mcp.py, aws_rds_mcp.py, aws_valkey_mcp.py, aws_msk_mcp.py |
| Security | 14 | aws_iam_mcp.py |
| Monitoring | 16 | aws_cloudwatch_mcp.py, aws_cloudtrail_mcp.py |
| Cost | 9 | aws_cost_mcp.py |
| Ops | 9 | aws_knowledge.py, aws_core_mcp.py, steampipe-query |

## Shared Module
- `cross_account.py` — 크로스 어카운트 STS AssumeRole (credential 캐싱 50분, ExternalId)
- `create_targets.py` — 8개 게이트웨이에 19개 타겟 생성 (Python/boto3)

## Rules
- Docker arm64 필수: `docker buildx --platform linux/arm64`
- Gateway URL: payload 기반 `GATEWAYS` dict에서 동적 선택
- 시스템 프롬프트: 역할별 (network/container/iac/data/security/monitoring/cost/ops)
- 폴백: MCP 연결 실패 시 Bedrock Direct
- Gateway Target: Python/boto3 필수 — CLI는 inlinePayload 문제
- 모든 타겟: `credentialProviderConfigurations: GATEWAY_IAM_ROLE` 필수
- VPC Lambda: pg8000 사용 (psycopg2 아님)
- 모든 Lambda: 읽기 전용 (reachability 경로 생성 제외)
