---
document_id: PRICE-TAX-001
title: 세금 및 통화 안내
document_type: tax_currency
content: '세금 및 통화 안내. 주요 활용 질문: 표시 가격에 부가세가 포함되나요?'
source_url: https://www.harbor-software.example/docs/PRICE-TAX-001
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
checksum: sha256:8ccba815396da1eff922443cb2bc84bf5d071c6edbfddac461c7efc171ec14ca
---

# 세금 및 통화 안내

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 국가·지역: KR (대한민국)
- 통화: KRW(원). 현재 원화 청구만 지원합니다.
- 환율: 해외 결제수단을 쓰더라도 청구는 원화로 하며, 카드사가 적용하는 환율은 카드사 기준을 따릅니다.
- 부가세: 모든 표시 가격과 청구 금액은 부가세 10%가 포함된 금액입니다.
- 청구 기준: 결제일에 청구하며, 세금계산서 또는 카드 매출전표에 공급가액과 부가세가 나뉘어 표시됩니다.

| 부가세 포함 금액 | 공급가액 | 부가세 |
|---|---|---|
| 19,000원 | 17,273원 | 1,727원 |
| 49,000원 | 44,545원 | 4,455원 |
| 499,800원 | 454,364원 | 45,436원 |

공급가액은 부가세 포함 금액 x 10 / 11을 원 단위로 반올림한 값입니다. (TAX-KR-01)

다중 통화(USD/JPY) 자동 정산은 현재 정책 검토 중(미확정)입니다.

## 이 문서로 답할 수 있는 질문

**Q. 표시 가격에 부가세가 포함되나요?**

A. 네. 하버소프트웨어의 모든 표시 가격과 청구 금액은 부가세 10%가 포함된 원화 금액입니다. 예를 들어 Backup Basic 월 19,000원은 공급가액 17,273원과 부가세 1,727원으로 나뉩니다.
