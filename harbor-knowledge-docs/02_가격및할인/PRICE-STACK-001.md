---
document_id: PRICE-STACK-001
title: 할인 중복 규칙
document_type: discount_stacking
content: '할인 중복 규칙. 주요 활용 질문: 두 할인을 함께 적용할 수 있나요?'
source_url: https://www.harbor-software.example/docs/PRICE-STACK-001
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
checksum: sha256:4e7a96f9c797af54e291fd16d0ff3520c95c117ae55dcb82377d14a740e7cf9e
---

# 할인 중복 규칙

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

## 할인 그룹과 적용 순서
1. 결제 주기 할인: 연간 결제 할인 (DISC-ANNUAL-15, DISC-ANNUAL-DHENT-20)
2. 고객 유형 할인: 교육기관 할인(DISC-EDU-10) 또는 비영리단체 할인(DISC-NPO-10) 중 하나
3. 프로모션: 겨울 신규 가입 프로모션 (PROMO-WELCOME-2026Q4)

## 중복 가능 여부
| 조합 | 중복 | 결과 |
|---|---|---|
| 연간 결제 할인 + 교육기관 할인 | 가능 | 순차 적용. Pro 49,000원 x 0.85 x 0.90 = 월 환산 37,485원 |
| 프로모션 + 교육기관 할인 | 가능 | 순차 적용. Pro 49,000원 x 0.90 x 0.90 = 39,690원 |
| 연간 결제 할인 + 프로모션 | 불가 | 할인율이 큰 연간 결제 할인만 적용 |
| 교육기관 할인 + 비영리단체 할인 | 불가 | 하나만 적용 |

## 최대 할인 한도
- 모든 할인을 적용한 뒤 총 할인율은 정가의 30%를 넘을 수 없습니다.
- 현재 공개된 할인 조합의 최대치는 DataHub Enterprise 연간 결제 20%와 교육기관 10%를 중복한 28%입니다.
- 계산은 중간 단계에서 반올림하지 않고 마지막에 원 미만을 절사합니다. (ROUND-KR-01)

## 이 문서로 답할 수 있는 질문

**Q. 두 할인을 함께 적용할 수 있나요?**

A. 조합에 따라 다릅니다. 연간 결제 할인과 교육기관 할인, 프로모션과 교육기관 할인은 함께 적용할 수 있습니다. 연간 결제 할인과 프로모션은 함께 적용할 수 없어 할인율이 큰 연간 결제 할인만 적용됩니다. 총 할인율은 30%를 넘을 수 없습니다.
