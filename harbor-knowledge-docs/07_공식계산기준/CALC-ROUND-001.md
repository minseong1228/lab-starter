---
document_id: CALC-ROUND-001
title: 반올림·절사 규칙
document_type: calculation_spec
content: '반올림·절사 규칙. 주요 활용 질문: 계산 금액의 원 단위는 어떻게 처리하나요?'
source_url: https://www.harbor-software.example/docs/CALC-ROUND-001
public_status: approved_public
effective_from: '2026-01-01'
effective_to: null
version: '1.0'
product_scope: ALL
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: calculation
calculation_rule_id: ROUND-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:3184c1ac7eda73c0b6e2d7b8e20a15c4731f6d5ec6fbed8d0070ae1cef01fe67
---

# 반올림·절사 규칙

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 규칙 ID: ROUND-KR-01
- 통화: KRW
- 연계 기능: 모든 금액 계산기
- 구조화 규칙: rules/ROUND-KR-01.json
- 테스트 사례: tests/ROUND-KR-01.tests.json

## 규칙
1. 일할 요금, 할인, 잔여 이용료, 위약금, 환불액은 최종 단계에서 원 미만을 절사합니다.
2. 중간 단계는 반올림하거나 절사하지 않습니다.
3. 부가세 분리와 공급가액의 부가세 계산만 원 단위로 반올림합니다(0.5 이상 올림).
4. 용량은 GB로 계산하고 10GB 단위로 올림합니다.
5. 계산기 결과는 다시 반올림하지 않고 그대로 안내합니다.

## 단계별 결과 비교
| 사례 | 설명 | 입력 | 기대 결과 |
|---|---|---|---|
| RND-01 | 일할 계산 19,000 x 16 / 31 의 단계별 처리 | expression=19000 * 16 / 31 | exact=9806.4516, floored_krw=9806, if_rounded_krw=9806 |
| RND-02 | 부가세 분리 41,650 x 10 / 11 의 단계별 처리 | expression=41650 * 10 / 11 | exact=37863.6364, rounded_supply_krw=37864, vat_krw=3786 |
| RND-03 | 할인 두 번 적용 19,000 x 0.85 x 0.90, 마지막에 한 번만 절사 | expression=19000 * 0.85 * 0.90 | exact=14535.0000, final_monthly_krw=14535 |
| RND-04 | 위약금 49,000 x 남은 개월 x 10%, 마지막에 절사 | expression=49000 * remaining_months * 0.1, remaining_months=233/31 | penalty_krw=36829 |

## 이 문서로 답할 수 있는 질문

**Q. 계산 금액의 원 단위는 어떻게 처리하나요?**

A. 일할 요금, 할인, 잔여 이용료, 위약금, 환불액은 최종 단계에서 원 미만을 절사하고 중간 단계는 반올림하지 않습니다. 부가세 계산만 원 단위로 반올림합니다.
