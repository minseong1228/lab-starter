---
document_id: CALC-INPUT-001
title: 계산 입력값 정의서
document_type: calculation_io
content: '계산 입력값 정의서. 주요 활용 질문: 계산하려면 어떤 정보가 필요한가요?'
source_url: https://www.harbor-software.example/docs/CALC-INPUT-001
public_status: approved_public
effective_from: '2026-01-01'
effective_to: null
version: '1.0'
product_scope: ALL
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: calculation
calculation_rule_id: null
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:6734b709d0b5f1650c844df8d5f764856330b5c5a78ba77fa514bdca53eef913
---

# 계산 입력값 정의서

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 연계 기능: 입력값 검증기
- 구조화 정의: rules/CALC-INPUT-001.json

| 필드 ID | 설명 | 자료형 | 단위 | 필수 여부 | 허용 범위 |
|---|---|---|---|---|---|
| plan | 요금제 코드 | 문자열 | 없음 | 필수 | BACKUP_BASIC, BACKUP_PRO, DATAHUB_STANDARD, DATAHUB_ENTERPRISE |
| billing | 결제 주기 | 문자열 | 없음 | 필수 | monthly, annual |
| term_start | 약정 또는 가입 시작일 | 날짜 | YYYY-MM-DD | 필수 | 2026-01-01 이후 |
| cancel_effective_date | 해지 효력일 | 날짜 | YYYY-MM-DD | 해지 계산 시 필수 | term_start 이후, 약정 종료일 이전 |
| signup_date | 월 결제 가입일 | 날짜 | YYYY-MM-DD | 일할 계산 시 필수 | 유효한 날짜 |
| used_paid_features | 유료 기능 사용 여부 | 불리언 | 없음 | 환불 계산 시 필수 | true, false |
| discount_codes | 할인 코드 목록 | 문자열 배열 | 없음 | 선택 | 공개 할인 코드 |
| customer | 고객 유형 | 문자열 | 없음 | 선택 | general, education, nonprofit |
| used | 원본 사용량 | 숫자 | GB 또는 TB | 용량 계산 시 필수 | 0 이상 |
| exempt_code | 공개 예외 코드 | 문자열 | 없음 | 선택 | EX-01 ~ EX-04 |

- 누락되거나 허용 범위를 벗어난 입력은 계산하지 않고 계산 예외 코드표(CALC-ERROR-001)의 코드를 반환합니다.
- 비밀번호, 카드 번호, 주민등록번호 같은 민감 정보는 입력값으로 요구하지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 계산하려면 어떤 정보가 필요한가요?**

A. 요금제, 결제 주기, 시작일이 기본적으로 필요하고, 해지 계산에는 해지 효력일, 환불 계산에는 유료 기능 사용 여부가 필요합니다. 비밀번호나 카드 번호 같은 민감 정보는 필요하지 않습니다.
