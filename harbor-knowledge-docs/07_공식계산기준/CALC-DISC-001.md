---
document_id: CALC-DISC-001
title: 할인 계산 명세
document_type: calculation_spec
content: '할인 계산 명세. 주요 활용 질문: 할인은 어떤 순서로 적용하나요?'
source_url: https://www.harbor-software.example/docs/CALC-DISC-001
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
checksum: sha256:19d0fde9df3a2e64116961f7ad0e168f16b11ae604c3e0b53786a0ed9505e3c5
---

# 할인 계산 명세

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 규칙 ID: DISCOUNT-KR-01
- 연계 기능: 가격 계산기
- 구조화 규칙: rules/DISCOUNT-KR-01.json
- 테스트 사례: tests/DISCOUNT-KR-01.tests.json

## 할인과 우선순위
| 순서 | 할인 코드 | 할인율 | 그룹 |
|---|---|---|---|
| 1 | DISC-ANNUAL-15 | 15% | 결제 주기 |
| 1 | DISC-ANNUAL-DHENT-20 | 20% | 결제 주기 |
| 2 | DISC-EDU-10 | 10% | 고객 유형 |
| 2 | DISC-NPO-10 | 10% | 고객 유형 |
| 3 | PROMO-WELCOME-2026Q4 | 10% | 프로모션 |

## 중복 여부와 최대 한도
- 서로 다른 그룹은 순서대로 곱해서 적용합니다.
- 연간 결제 할인과 프로모션은 중복할 수 없고 할인율이 큰 쪽만 적용합니다.
- 같은 그룹의 할인은 하나만 적용합니다.
- 총 할인율은 30%를 넘을 수 없습니다.
- 중간 단계는 반올림하지 않고 마지막에 원 미만을 절사합니다.

## 테스트 사례 (중복 할인 포함, 계산 스크립트로 검증)
| 사례 | 설명 | 입력 | 기대 결과 |
|---|---|---|---|
| DIS-01 | Harbor Backup Pro 연간 결제, 할인 DISC-ANNUAL-15, 고객 general | plan=BACKUP_PRO, billing=annual, discount_codes=['DISC-ANNUAL-15'], customer=general, promo_active=True | base_monthly_krw=49000, applied=['DISC-ANNUAL-15'], rejected=[], steps=[{'code': 'DISC-ANNUAL-15', 'price_after_exact': '41650.00'}], cap_applied=False, final_monthly_krw=41650, annual_charge_krw=499800 |
| DIS-02 | Harbor Backup Pro 월 결제, 할인 PROMO-WELCOME-2026Q4, 고객 general | plan=BACKUP_PRO, billing=monthly, discount_codes=['PROMO-WELCOME-2026Q4'], customer=general, promo_active=True | base_monthly_krw=49000, applied=['PROMO-WELCOME-2026Q4'], rejected=[], steps=[{'code': 'PROMO-WELCOME-2026Q4', 'price_after_exact': '44100.00'}], cap_applied=False, final_monthly_krw=44100, annual_charge_krw=None |
| DIS-03 | Harbor Backup Pro 연간 결제, 할인 DISC-ANNUAL-15, PROMO-WELCOME-2026Q4, 고객 general | plan=BACKUP_PRO, billing=annual, discount_codes=['DISC-ANNUAL-15', 'PROMO-WELCOME-2026Q4'], customer=general, promo_active=True | base_monthly_krw=49000, applied=['DISC-ANNUAL-15'], rejected=[{'code': 'PROMO-WELCOME-2026Q4', 'reason': '연간 결제 할인과 프로모션은 중복 불가, 할인율이 큰 쪽만 적용'}], steps=[{'code': 'DISC-ANNUAL-15', 'price_after_exact': '41650.00'}], cap_applied=False, final_monthly_krw=41650, annual_charge_krw=499800 |
| DIS-04 | Harbor Backup Pro 연간 결제, 할인 DISC-ANNUAL-15, DISC-EDU-10, 고객 education | plan=BACKUP_PRO, billing=annual, discount_codes=['DISC-ANNUAL-15', 'DISC-EDU-10'], customer=education, promo_active=True | base_monthly_krw=49000, applied=['DISC-ANNUAL-15', 'DISC-EDU-10'], rejected=[], steps=[{'code': 'DISC-ANNUAL-15', 'price_after_exact': '41650.00'}, {'code': 'DISC-EDU-10', 'price_after_exact': '37485.00'}], cap_applied=False, final_monthly_krw=37485, annual_charge_krw=449820 |
| DIS-05 | Harbor Backup Pro 월 결제, 할인 PROMO-WELCOME-2026Q4, DISC-EDU-10, 고객 education | plan=BACKUP_PRO, billing=monthly, discount_codes=['PROMO-WELCOME-2026Q4', 'DISC-EDU-10'], customer=education, promo_active=True | base_monthly_krw=49000, applied=['DISC-EDU-10', 'PROMO-WELCOME-2026Q4'], rejected=[], steps=[{'code': 'DISC-EDU-10', 'price_after_exact': '44100.00'}, {'code': 'PROMO-WELCOME-2026Q4', 'price_after_exact': '39690.00'}], cap_applied=False, final_monthly_krw=39690, annual_charge_krw=None |
| DIS-06 | Harbor Backup Pro 연간 결제, 할인 DISC-ANNUAL-15, DISC-EDU-10, PROMO-WELCOME-2026Q4, 고객 education | plan=BACKUP_PRO, billing=annual, discount_codes=['DISC-ANNUAL-15', 'DISC-EDU-10', 'PROMO-WELCOME-2026Q4'], customer=education, promo_active=True | base_monthly_krw=49000, applied=['DISC-ANNUAL-15', 'DISC-EDU-10'], rejected=[{'code': 'PROMO-WELCOME-2026Q4', 'reason': '연간 결제 할인과 프로모션은 중복 불가, 할인율이 큰 쪽만 적용'}], steps=[{'code': 'DISC-ANNUAL-15', 'price_after_exact': '41650.00'}, {'code': 'DISC-EDU-10', 'price_after_exact': '37485.00'}], cap_applied=False, final_monthly_krw=37485, annual_charge_krw=449820 |
| DIS-07 | Harbor Backup Pro 월 결제, 할인 DISC-EDU-10, DISC-NPO-10, 고객 education | plan=BACKUP_PRO, billing=monthly, discount_codes=['DISC-EDU-10', 'DISC-NPO-10'], customer=education, promo_active=True | base_monthly_krw=49000, applied=['DISC-EDU-10'], rejected=[{'code': 'DISC-NPO-10', 'reason': '비영리단체 인증 고객만 대상'}], steps=[{'code': 'DISC-EDU-10', 'price_after_exact': '44100.00'}], cap_applied=False, final_monthly_krw=44100, annual_charge_krw=None |
| DIS-08 | Harbor DataHub Enterprise 연간 결제, 할인 DISC-ANNUAL-DHENT-20, DISC-EDU-10, 고객 education | plan=DATAHUB_ENTERPRISE, billing=annual, discount_codes=['DISC-ANNUAL-DHENT-20', 'DISC-EDU-10'], customer=education, promo_active=True | base_monthly_krw=129000, applied=['DISC-ANNUAL-DHENT-20', 'DISC-EDU-10'], rejected=[], steps=[{'code': 'DISC-ANNUAL-DHENT-20', 'price_after_exact': '103200.00'}, {'code': 'DISC-EDU-10', 'price_after_exact': '92880.00'}], cap_applied=False, final_monthly_krw=92880, annual_charge_krw=1114560 |
| DIS-09 | Harbor Backup Basic 월 결제, 할인 DISC-EDU-10, 고객 general | plan=BACKUP_BASIC, billing=monthly, discount_codes=['DISC-EDU-10'], customer=general, promo_active=True | base_monthly_krw=19000, applied=[], rejected=[{'code': 'DISC-EDU-10', 'reason': '교육기관 인증 고객만 대상'}], steps=[], cap_applied=False, final_monthly_krw=19000, annual_charge_krw=None |
| DIS-10 | Harbor Backup Basic 월 결제, 할인 PROMO-WELCOME-2026Q4, 고객 general | plan=BACKUP_BASIC, billing=monthly, discount_codes=['PROMO-WELCOME-2026Q4'], customer=general, promo_active=False | base_monthly_krw=19000, applied=[], rejected=[{'code': 'PROMO-WELCOME-2026Q4', 'reason': '프로모션 기간 아님'}], steps=[], cap_applied=False, final_monthly_krw=19000, annual_charge_krw=None |
| DIS-11 | Harbor DataHub Standard 월 결제, 할인 PROMO-WELCOME-2026Q4, 고객 general | plan=DATAHUB_STANDARD, billing=monthly, discount_codes=['PROMO-WELCOME-2026Q4'], customer=general, promo_active=True | base_monthly_krw=39000, applied=[], rejected=[{'code': 'PROMO-WELCOME-2026Q4', 'reason': '대상 요금제 아님'}], steps=[], cap_applied=False, final_monthly_krw=39000, annual_charge_krw=None |
| DIS-12 | Harbor Backup Basic 연간 결제, 할인 DISC-ANNUAL-15, DISC-NPO-10, 고객 nonprofit | plan=BACKUP_BASIC, billing=annual, discount_codes=['DISC-ANNUAL-15', 'DISC-NPO-10'], customer=nonprofit, promo_active=True | base_monthly_krw=19000, applied=['DISC-ANNUAL-15', 'DISC-NPO-10'], rejected=[], steps=[{'code': 'DISC-ANNUAL-15', 'price_after_exact': '16150.00'}, {'code': 'DISC-NPO-10', 'price_after_exact': '14535.00'}], cap_applied=False, final_monthly_krw=14535, annual_charge_krw=174420 |

## 이 문서로 답할 수 있는 질문

**Q. 할인은 어떤 순서로 적용하나요?**

A. 결제 주기 할인(연간 결제), 고객 유형 할인(교육기관 또는 비영리단체), 프로모션 순서로 적용합니다. 연간 결제 할인과 프로모션은 중복되지 않아 할인율이 큰 쪽만 적용하고, 총 할인율은 30%를 넘지 않습니다.
