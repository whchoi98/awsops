# Components Module — Shared React Components (18개)

## layout/ (3)
- `Sidebar.tsx` — 메인 네비게이션 (6개 그룹) + Sign Out + AccountSelector + 계정별 기능 필터링
- `Header.tsx` — 페이지 헤더 (새로고침, ONLINE 상태)
- `AccountSelector.tsx` — 어카운트 선택 드롭다운 (멀티 어카운트 모드에서만 표시)

## providers/ (1)
- `ClientProviders.tsx` — 클라이언트 프로바이더 래퍼 (LanguageProvider + AccountProvider)

## dashboard/ (5)
- `StatsCard.tsx` — 통계 카드 (color prop: 이름 문자열)
- `LiveResourceCard.tsx` — 실시간 리소스 카드
- `CategoryCard.tsx` — 카테고리 카드
- `StatusBadge.tsx` — 상태 배지 (`status` prop만)
- `AccountBadge.tsx` — 어카운트 배지 (accountId → alias + 컬러 도트)

## charts/ (3)
- `BarChartCard.tsx`, `LineChartCard.tsx`, `PieChartCard.tsx` — Recharts 래퍼

## table/ (1)
- `DataTable.tsx` — 범용 데이터 테이블 (정렬, render 함수, 멀티어카운트 Account 컬럼 자동 추가)

## report/ (1)
- `ReportMarkdown.tsx` — 진단 리포트 마크다운 렌더러 (ReactMarkdown + remarkGfm, 다크 테마)

## k8s/ (4)
- `K9sResourceTable.tsx`, `K9sDetailPanel.tsx`, `K9sClusterHeader.tsx`, `NamespaceFilter.tsx`

## Rules
- 모든 컴포넌트: `export default`
- Tailwind: navy-*, accent-* 테마 토큰 사용
- color prop: 이름 문자열 ('cyan', 'green', 'purple') — hex 금지
- Sign Out: Sidebar 로고 옆 → `POST /api/auth` (HttpOnly 쿠키 서버 사이드 삭제)
