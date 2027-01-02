---
document_id: REFUND-POL-001
title: 환불 정책
document_type: refund_policy
content: '환불 정책. 주요 활용 질문: 결제 후 환불받을 수 있나요?'
source_url: https://www.harbor-software.example/docs/REFUND-POL-001
public_status: approved_public
effective_from: '2026-07-01'
effective_to: null
version: '1.1'
product_scope:
- HB-BACKUP
- HB-DATAHUB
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
owner_team: 고객정책팀
confidentiality: public
status: active
checksum: sha256:99bb10dae16d62610fff2069def631bf2e007bf2b013953f70a67e0b9110e08f
---

# 환불 정책

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 정책 ID: REFUND-POL-001
- 버전: 1.1

## 환불 가능 조건
1. 결제일부터 7일 이내에 요청하고 유료 기능을 사용하지 않았다면 결제액 전액을 환불합니다. 결제일을 0일째로 세어 7일째까지 가능합니다.
2. 연간 결제를 약정 중간에 해지하면 잔여 이용료에서 위약금을 뺀 금액을 환불합니다. (REMAIN-POL-001, PENALTY-POL-001)
3. 회사 귀책 사유 등 공개된 예외에 해당하면 예외 기준을 적용합니다. (EXCEPT-POL-001)

## 환불 제외 항목
- 월 결제에서 7일이 지났거나 유료 기능을 사용한 경우의 해당 결제 기간 요금
- 부가 서비스 요금 중 이미 이용한 기간의 요금
- 추가 용량 등 사용량 기반 요금

## 처리 기준
- 환불액 = 잔여 이용료 - 위약금. 결과가 음수이면 환불액은 0원이며 차액을 따로 청구하지 않습니다.
- 프로모션 할인을 받은 결제는 실제 결제한 금액을 기준으로 환불합니다.
- 계산 순서는 REFUND-KR-01을 따릅니다.

## 예시
| 상황 | 환불액 |
|---|---|
| Backup Basic 월 19,000원 결제 5일 뒤, 미사용 | 19,000원 |
| Backup Basic 월 결제 8일 뒤 | 0원 |
| Backup Pro 연간 499,800원, 2026-03-01 시작, 2026-06-30 해지 | 332,743원 - 39,200원 = 293,543원 |

## 이 문서로 답할 수 있는 질문

**Q. 결제 후 환불받을 수 있나요?**

A. 결제일부터 7일 이내에 요청하고 유료 기능을 사용하지 않았다면 전액 환불받을 수 있습니다. 월 결제는 그 뒤로는 해당 기간 요금이 환불되지 않고 기간 말일까지 이용합니다. 연간 결제를 중간에 해지하면 잔여 이용료에서 위약금을 뺀 금액을 환불합니다.
