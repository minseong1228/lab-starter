---
document_id: CALC-TAX-001
title: 세금 계산 명세
document_type: calculation_spec
content: '세금 계산 명세. 주요 활용 질문: 부가세는 어떻게 계산하나요?'
source_url: https://www.harbor-software.example/docs/CALC-TAX-001
public_status: approved_public
effective_from: '2026-01-01'
effective_to: null
version: '1.0'
product_scope: ALL
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: tax
calculation_rule_id: TAX-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 재무팀
confidentiality: public
status: active
checksum: sha256:57bf80dc8045ace0017d2e9cfe8eee680a7cf01d3fa598a030b2be2f775a7a35
---

# 세금 계산 명세

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 규칙 ID: TAX-KR-01
- 국가·지역: KR
- 세율: 부가세 10%
- 연계 기능: 세금 계산기
- 구조화 규칙: rules/TAX-KR-01.json
- 테스트 사례: tests/TAX-KR-01.tests.json

## 기준
- 표시 가격은 부가세 포함 방식입니다.
- 공급가액 = 부가세 포함 금액 x 10 / 11, 원 단위 반올림 (0.5 이상 올림)
- 부가세 = 부가세 포함 금액 - 공급가액
- 공급가액에서 부가세를 구할 때는 공급가액 x 10%를 원 단위 반올림합니다.

## 테스트 사례 (통화, 반올림 포함, 계산 스크립트로 검증)
| 사례 | 설명 | 입력 | 기대 결과 |
|---|---|---|---|
| TAX-01 | 부가세 포함가 19,000원 | mode=inclusive, amount_krw=19000 | inclusive_krw=19000, supply_krw=17273, vat_krw=1727 |
| TAX-02 | 부가세 포함가 49,000원 | mode=inclusive, amount_krw=49000 | inclusive_krw=49000, supply_krw=44545, vat_krw=4455 |
| TAX-03 | 부가세 포함가 17,100원 | mode=inclusive, amount_krw=17100 | inclusive_krw=17100, supply_krw=15545, vat_krw=1555 |
| TAX-04 | 부가세 포함가 41,650원 | mode=inclusive, amount_krw=41650 | inclusive_krw=41650, supply_krw=37864, vat_krw=3786 |
| TAX-05 | 부가세 포함가 499,800원 | mode=inclusive, amount_krw=499800 | inclusive_krw=499800, supply_krw=454364, vat_krw=45436 |
| TAX-06 | 부가세 포함가 9,806원 | mode=inclusive, amount_krw=9806 | inclusive_krw=9806, supply_krw=8915, vat_krw=891 |
| TAX-07 | 공급가액 10,005원 | mode=supply, amount_krw=10005 | supply_krw=10005, vat_krw=1001, inclusive_krw=11006 |
| TAX-08 | 공급가액 10,004원 | mode=supply, amount_krw=10004 | supply_krw=10004, vat_krw=1000, inclusive_krw=11004 |
| TAX-09 | 부가세 포함가 1원 | mode=inclusive, amount_krw=1 | inclusive_krw=1, supply_krw=1, vat_krw=0 |
| TAX-10 | 부가세 포함가 129,000원 | mode=inclusive, amount_krw=129000 | inclusive_krw=129000, supply_krw=117273, vat_krw=11727 |

## 이 문서로 답할 수 있는 질문

**Q. 부가세는 어떻게 계산하나요?**

A. 표시 가격은 부가세 10%가 포함된 금액입니다. 공급가액은 포함 금액 x 10 / 11을 원 단위로 반올림하고, 부가세는 포함 금액에서 공급가액을 뺀 값입니다. 예를 들어 19,000원은 공급가액 17,273원, 부가세 1,727원입니다.
