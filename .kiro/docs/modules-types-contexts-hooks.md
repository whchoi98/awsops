# Types, Contexts, Hooks Modules

## Types (`src/types/`)
- `aws.ts` — AWS/K8s 리소스 타입 정의 (EC2, S3, RDS, Lambda, VPC, IAM, ECS, DynamoDB, Cost, K8s, Trivy, 차트/통계 UI 타입)
- 여러 모듈에 걸쳐 사용되는 공유 타입은 이 디렉토리에 배치
- interface: 객체 형태, type alias: 유니온/기본 타입

## Contexts (`src/contexts/`)
- `AccountContext.tsx` — 멀티 어카운트 컨텍스트 프로바이더
  - `AccountProvider` (default export): 앱 전체 계정 상태 래핑
  - `useAccountContext()` (named export): 현재 계정, 계정 목록, 기능 플래그 반환
  - `ALL_ACCOUNTS` (named export): `'__all__'` 센티넬 상수
  - `refetchAccounts()`: 계정 추가/삭제 후 컨텍스트 갱신
  - localStorage 영속화 (`awsops_current_account` key, try/catch 보호)
  - `getFeatures()`: "All Accounts" 모드에서 모든 계정 기능의 union 반환
  - 컨텍스트 값 `useMemo`로 메모이제이션

## Hooks (`src/hooks/`)
- 현재 비어 있음 — 페이지에서 `useAccountContext()` 직접 사용

## Rules
- 모든 파일: `'use client'` 디렉티브
- Provider: `export default`, Hook: named export
- 모든 fetch URL: `/awsops/api/*` 접두사
