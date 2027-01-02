---
document_id: PRICE-PRORATE-001
title: 일할 계산 정책
document_type: proration_policy
content: '일할 계산 정책. 주요 활용 질문: 월 중간에 가입하면 얼마를 내나요?'
source_url: https://www.harbor-software.example/docs/PRICE-PRORATE-001
public_status: approved_public
effective_from: '2026-01-01'
effective_to: null
version: '1.0'
product_scope:
- BACKUP_BASIC
- BACKUP_PRO
- DATAHUB_STANDARD
- DATAHUB_ENTERPRISE
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: pricing
calculation_rule_id: PRORATE-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:188202296454e56868bbfdafc4f04f65a56453d8a1d7496e6c99e4084f2bbc80
---

# 일할 계산 정책

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 계산 규칙 ID: PRORATE-KR-01
- 적용 대상: 월 결제 신규 가입의 첫 달

## 기준
1. 월 중간에 가입하면 첫 달은 가입일(포함)부터 그 달 말일까지의 일수만큼 일 단위로 계산합니다.
2. 기준 일수는 가입한 달의 실제 일수(28, 29, 30, 31일)입니다. 윤년 2월은 29일입니다.
3. 첫 달 요금 = 월 이용료 x 이용 일수 / 그 달 일수. 원 미만은 절사합니다.
4. 다음 달부터는 매월 가입일에 한 달 요금이 청구됩니다.
5. 연간 결제는 일할하지 않고 12개월분을 한 번에 결제합니다.
6. 해지한 달의 남은 일수는 월 결제에서 환불하지 않습니다. 결제 기간 말일까지 이용할 수 있습니다.

## 예시
| 요금제 | 가입일 | 그 달 일수 | 이용 일수 | 첫 달 요금 |
|---|---|---|---|---|
| BACKUP_BASIC | 2026-12-16 | 31 | 16 | 9,806원 |
| BACKUP_PRO | 2026-01-31 | 31 | 1 | 1,580원 |
| BACKUP_BASIC | 2028-02-28 (윤년) | 29 | 2 | 1,310원 |
| BACKUP_BASIC | 2027-02-28 | 28 | 1 | 678원 |

## 이 문서로 답할 수 있는 질문

**Q. 월 중간에 가입하면 얼마를 내나요?**

A. 월 결제라면 첫 달은 가입일을 포함해 그 달 말일까지 쓴 일수만큼 일할로 계산합니다. 예를 들어 Harbor Backup Basic(월 19,000원)을 12월 16일에 가입하면 16일치인 19,000원 x 16 / 31 = 9,806원을 내고, 다음 달부터 매월 16일에 19,000원이 청구됩니다.
