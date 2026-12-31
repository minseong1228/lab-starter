---
document_id: CALC-PENALTY-001
title: 위약금 계산 명세
document_type: calculation_spec
content: '위약금 계산 명세. 주요 활용 질문: 위약금은 어떻게 계산하나요?'
source_url: https://www.harbor-software.example/docs/CALC-PENALTY-001
public_status: approved_public
effective_from: '2026-07-01'
effective_to: null
version: '1.2'
product_scope:
- BACKUP_BASIC
- BACKUP_PRO
- DATAHUB_STANDARD
- DATAHUB_ENTERPRISE
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: penalty
calculation_rule_id: PENALTY-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:17010765f3b62b7fd9d22e757ebe2378789ac95951b5a5ceacf73e0ab63314b2
---

# 위약금 계산 명세

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 규칙 ID: PENALTY-KR-01
- 버전: 1.2
- 연계 기능: 위약금 계산기
- 구조화 규칙: rules/PENALTY-KR-01.json
- 테스트 사례: tests/PENALTY-KR-01.tests.json

## 대상
연간 결제 약정 기간 중간에 해지하는 고객. 월 결제 고객은 위약금이 없습니다.

## 계산식
- 위약금 = 월 정가 x 남은 계약 기간(월) x 10%
- 남은 계약 기간(월): 해지 효력일이 속한 계약월은 해지 효력일까지 사용한 일수(효력일 포함)를 그 계약월 일수로 나눈 만큼 사용한 것으로 보고, 이후 계약월을 더합니다.
- 원 미만은 절사합니다.

## 면제 조건
EX-01 7일 이내 청약 철회, EX-02 회사 귀책 중대 장애, EX-03 약관 변경에 따른 해지, EX-04 무료 체험 취소

## 공개 범위
이 문서는 고객에게 설명할 수 있는 공개 계산 기준입니다. 내부 실행 규칙의 시스템 설정값은 포함하지 않습니다.

## 테스트 사례 (계산 스크립트로 검증)
| 사례 | 설명 | 입력 | 기대 결과 |
|---|---|---|---|
| PEN-01 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 해지 효력일 2026-06-30 | plan=BACKUP_PRO, billing=annual, term_start=2026-03-01, cancel_effective_date=2026-06-30 | remaining_months=8.0, remaining_months_fraction=8/1, penalty_krw=39200 |
| PEN-02 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 해지 효력일 2026-07-15 | plan=BACKUP_PRO, billing=annual, term_start=2026-03-01, cancel_effective_date=2026-07-15 | remaining_months=7.5161, remaining_months_fraction=233/31, penalty_krw=36829 |
| PEN-03 | Harbor Backup Basic 연간 결제, 시작 2027-03-01, 해지 효력일 2027-09-01 | plan=BACKUP_BASIC, billing=annual, term_start=2027-03-01, cancel_effective_date=2027-09-01 | remaining_months=5.9667, remaining_months_fraction=179/30, penalty_krw=11336 |
| PEN-04 | Harbor Backup Pro 월 결제, 시작 2026-03-01, 해지 효력일 2026-06-30 | plan=BACKUP_PRO, billing=monthly, term_start=2026-03-01, cancel_effective_date=2026-06-30 | penalty_krw=0, remaining_months=None |
| PEN-05 | Harbor DataHub Enterprise 연간 결제, 시작 2026-01-31, 해지 효력일 2026-02-28 | plan=DATAHUB_ENTERPRISE, billing=annual, term_start=2026-01-31, cancel_effective_date=2026-02-28 | remaining_months=10.9677, remaining_months_fraction=340/31, penalty_krw=141483 |
| PEN-06 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 해지 효력일 2026-06-30, 면제 EX-02 | plan=BACKUP_PRO, billing=annual, term_start=2026-03-01, cancel_effective_date=2026-06-30, exempt_code=EX-02 | penalty_krw=0, exempt_code=EX-02 |
| PEN-07 | Harbor Backup Basic 연간 결제, 시작 2026-03-01, 해지 효력일 2027-02-28 | plan=BACKUP_BASIC, billing=annual, term_start=2026-03-01, cancel_effective_date=2027-02-28 | remaining_months=0.0, remaining_months_fraction=0/1, penalty_krw=0 |
| PEN-08 | Harbor Backup Pro 연간 결제, 시작 2028-02-29, 해지 효력일 2028-03-15 | plan=BACKUP_PRO, billing=annual, term_start=2028-02-29, cancel_effective_date=2028-03-15 | remaining_months=11.4483, remaining_months_fraction=332/29, penalty_krw=56096 |

## 이 문서로 답할 수 있는 질문

**Q. 위약금은 어떻게 계산하나요?**

A. 연간 결제 중도 해지 위약금은 월 정가 x 남은 계약 기간(월) x 10%로 계산하고 원 미만은 절사합니다. 예를 들어 Backup Pro(월 49,000원)를 2026-03-01에 시작해 2026-06-30에 해지하면 남은 8개월 x 49,000원 x 10% = 39,200원입니다.
