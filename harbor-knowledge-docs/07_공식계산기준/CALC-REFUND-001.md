---
document_id: CALC-REFUND-001
title: 환불액 계산 명세
document_type: calculation_spec
content: '환불액 계산 명세. 주요 활용 질문: 환불액은 어떤 순서로 계산하나요?'
source_url: https://www.harbor-software.example/docs/CALC-REFUND-001
public_status: approved_public
effective_from: '2026-07-01'
effective_to: null
version: '1.1'
product_scope:
- BACKUP_BASIC
- BACKUP_PRO
- DATAHUB_STANDARD
- DATAHUB_ENTERPRISE
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: refund
calculation_rule_id: REFUND-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:559405b86907fcd2601f307b744d864609ba561308c59ede5da583354ee03fc8
---

# 환불액 계산 명세

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 규칙 ID: REFUND-KR-01
- 정책 ID: REFUND-POL-001
- 통화: KRW
- 연계 기능: 환불 계산기
- 구조화 규칙: rules/REFUND-KR-01.json
- 테스트 사례: tests/REFUND-KR-01.tests.json

## 계산 순서
1. 결제액 확인 (프로모션 할인이 있으면 실제 결제액)
2. 결제일부터 7일 이내이고 유료 기능을 사용하지 않았으면 전액 환불
3. 월 결제이고 7일이 지났거나 사용했으면 환불 0원
4. 연간 결제 중도 해지는 잔여 이용료(REMAIN-KR-01)에서 위약금(PENALTY-KR-01)을 뺌
5. 결과가 음수이면 환불 0원, 차액은 청구하지 않음

## 테스트 사례 (경곗값, 예외 포함, 계산 스크립트로 검증)
| 사례 | 설명 | 입력 | 기대 결과 |
|---|---|---|---|
| REF-01 | Harbor Backup Basic 월 결제, 시작 2026-12-01, 요청 2026-12-05, 사용 안 함 | plan=BACKUP_BASIC, billing=monthly, term_start=2026-12-01, request_date=2026-12-05, used_paid_features=False, promo_discount_krw=0 | paid_krw=19000, refund_krw=19000, reason=결제 후 7일 이내, 유료 기능 미사용: 전액 환불 |
| REF-02 | Harbor Backup Basic 월 결제, 시작 2026-12-01, 요청 2026-12-08, 사용 안 함 | plan=BACKUP_BASIC, billing=monthly, term_start=2026-12-01, request_date=2026-12-08, used_paid_features=False, promo_discount_krw=0 | paid_krw=19000, refund_krw=19000, reason=결제 후 7일 이내, 유료 기능 미사용: 전액 환불 |
| REF-03 | Harbor Backup Basic 월 결제, 시작 2026-12-01, 요청 2026-12-09, 사용 안 함 | plan=BACKUP_BASIC, billing=monthly, term_start=2026-12-01, request_date=2026-12-09, used_paid_features=False, promo_discount_krw=0 | paid_krw=19000, refund_krw=0, reason=월 결제는 7일 경과 또는 사용 시 환불 없음, 결제 기간 말일까지 이용 |
| REF-04 | Harbor Backup Pro 월 결제, 시작 2026-12-01, 요청 2026-12-03, 사용 함 | plan=BACKUP_PRO, billing=monthly, term_start=2026-12-01, request_date=2026-12-03, used_paid_features=True, promo_discount_krw=0 | paid_krw=49000, refund_krw=0, reason=월 결제는 7일 경과 또는 사용 시 환불 없음, 결제 기간 말일까지 이용 |
| REF-05 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 요청 2026-06-30, 사용 함 | plan=BACKUP_PRO, billing=annual, term_start=2026-03-01, request_date=2026-06-30, used_paid_features=True, promo_discount_krw=0 | paid_krw=499800, remaining_fee_krw=332743, remaining_days=243, total_days=365, penalty_krw=39200, refund_krw=293543, extra_charge_krw=0, reason=연간 선결제 중도 해지: 잔여 이용료에서 위약금을 뺌 |
| REF-06 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 요청 2026-03-04, 사용 안 함 | plan=BACKUP_PRO, billing=annual, term_start=2026-03-01, request_date=2026-03-04, used_paid_features=False, promo_discount_krw=0 | paid_krw=499800, refund_krw=499800, penalty_krw=0, reason=결제 후 7일 이내, 유료 기능 미사용: 전액 환불 |
| REF-07 | Harbor Backup Basic 연간 결제, 시작 2026-03-01, 요청 2027-02-20, 사용 함 | plan=BACKUP_BASIC, billing=annual, term_start=2026-03-01, request_date=2027-02-20, used_paid_features=True, promo_discount_krw=0 | paid_krw=193800, remaining_fee_krw=4247, remaining_days=8, total_days=365, penalty_krw=542, refund_krw=3705, extra_charge_krw=0, reason=연간 선결제 중도 해지: 잔여 이용료에서 위약금을 뺌 |
| REF-08 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 요청 2026-06-30, 사용 함 | plan=BACKUP_PRO, billing=annual, term_start=2026-03-01, request_date=2026-06-30, used_paid_features=True, exempt_code=EX-02, promo_discount_krw=0 | paid_krw=499800, remaining_fee_krw=332743, remaining_days=243, total_days=365, penalty_krw=0, refund_krw=332743, extra_charge_krw=0, reason=연간 선결제 중도 해지: 잔여 이용료에서 위약금을 뺌 |
| REF-09 | Harbor Backup Basic 월 결제, 시작 2026-12-10, 요청 2026-12-12, 사용 안 함 | plan=BACKUP_BASIC, billing=monthly, term_start=2026-12-10, request_date=2026-12-12, used_paid_features=False, promo_discount_krw=1900 | paid_krw=17100, refund_krw=17100, reason=결제 후 7일 이내, 유료 기능 미사용: 전액 환불 |
| REF-10 | Harbor DataHub Standard 연간 결제, 시작 2027-03-01, 요청 2027-09-01, 사용 함 | plan=DATAHUB_STANDARD, billing=annual, term_start=2027-03-01, request_date=2027-09-01, used_paid_features=True, promo_discount_krw=0 | paid_krw=397800, remaining_fee_krw=196726, remaining_days=181, total_days=366, penalty_krw=23270, refund_krw=173456, extra_charge_krw=0, reason=연간 선결제 중도 해지: 잔여 이용료에서 위약금을 뺌 |

## 이 문서로 답할 수 있는 질문

**Q. 환불액은 어떤 순서로 계산하나요?**

A. 먼저 실제 결제액을 확인하고, 결제일부터 7일 이내이며 유료 기능을 쓰지 않았다면 전액 환불합니다. 월 결제는 그 뒤 환불이 없고, 연간 결제 중도 해지는 잔여 이용료에서 위약금을 뺀 금액이 환불액입니다. 결과가 음수이면 0원입니다.
