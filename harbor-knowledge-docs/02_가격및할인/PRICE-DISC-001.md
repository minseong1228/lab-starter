---
document_id: PRICE-DISC-001
title: 할인 정책
document_type: discount_policy
content: '할인 정책. 주요 활용 질문: 연간 결제 할인은 얼마인가요?'
source_url: https://www.harbor-software.example/docs/PRICE-DISC-001
public_status: approved_public
effective_from: '2026-07-01'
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
policy_type: discount
calculation_rule_id: DISCOUNT-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:7334715d27149074b761652d5da0f8c2f37070f049f3825247b75fd753a1584c
---

# 할인 정책

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

| 할인 코드 | 할인 | 대상 | 할인율 | 적용 기간 | 제외 조건 |
|---|---|---|---|---|---|
| DISC-ANNUAL-15 | 연간 결제 할인 | BACKUP_BASIC, BACKUP_PRO, DATAHUB_STANDARD 연간 결제 | 15% | 상시 | 월 결제, 부가 서비스 |
| DISC-ANNUAL-DHENT-20 | 연간 결제 할인 (DataHub Enterprise) | DATAHUB_ENTERPRISE 연간 결제 | 20% | 상시 | 월 결제, 부가 서비스 |
| DISC-EDU-10 | 교육기관 할인 | 교육기관 인증 고객 | 10% | 상시 | 인증 전 결제분 |
| DISC-NPO-10 | 비영리단체 할인 | 비영리단체 인증 고객 | 10% | 상시 | 인증 전 결제분 |

- 연간 결제 할인 적용 예: Backup Pro 월 49,000원 x 85% = 월 환산 41,650원, 연 499,800원
- 교육기관 할인과 비영리단체 할인은 같은 고객 유형 할인이므로 둘 중 하나만 적용됩니다.
- 중복 적용 규칙은 PRICE-STACK-001을 참고하세요.
- 교육기관과 비영리단체 인증은 콘솔 > 계정 > 기관 인증에서 서류를 제출합니다.

## 이 문서로 답할 수 있는 질문

**Q. 연간 결제 할인은 얼마인가요?**

A. 연간 결제 할인은 15%입니다. 예를 들어 Harbor Backup Pro는 월 49,000원이 월 환산 41,650원이 되어 1년에 499,800원을 결제합니다. Harbor DataHub Enterprise는 연간 결제 할인이 20%로, 월 129,000원이 월 환산 103,200원입니다.
