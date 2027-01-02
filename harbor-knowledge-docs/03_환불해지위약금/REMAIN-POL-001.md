---
document_id: REMAIN-POL-001
title: 잔여 이용료 정책
document_type: remaining_fee_policy
content: '잔여 이용료 정책. 주요 활용 질문: 남은 기간의 요금은 돌려받나요?'
source_url: https://www.harbor-software.example/docs/REMAIN-POL-001
public_status: approved_public
effective_from: '2026-07-01'
effective_to: null
version: '1.0'
product_scope:
- HB-BACKUP
- HB-DATAHUB
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: refund
calculation_rule_id: REMAIN-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 고객정책팀
confidentiality: public
status: active
checksum: sha256:a74dbd6e2fa05f5b7186b15b458fed8be1fc62ee70430ec269b10c2ca96454e4
---

# 잔여 이용료 정책

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 계산 규칙 ID: REMAIN-KR-01
- 적용 상품: 연간 결제한 HB-BACKUP, HB-DATAHUB

## 기준
1. 연간 결제는 12개월분을 선납하는 방식입니다.
2. 연간 결제 고객이 약정 중간에 해지하면 미사용 기간에 해당하는 선납금을 일 단위로 계산해 잔여 이용료로 산정합니다.
3. 잔여 이용료 = 연간 선납액 x 남은 일수 / 약정 전체 일수. 원 미만은 절사합니다.
4. 남은 일수는 해지 효력일 다음 날부터 약정 종료일까지이며, 해지 효력일은 사용한 날에 포함합니다.
5. 약정 전체 일수는 약정 시작일부터 종료일까지이며 윤년이 포함되면 366일입니다.
6. 실제 환불액은 잔여 이용료에서 위약금을 뺀 금액입니다.
7. 월 결제 고객은 선납금이 없으며, 해지한 결제 기간의 남은 일수는 환불하지 않습니다.

## 예시
| 요금제 | 약정 시작 | 해지 효력일 | 전체 일수 | 남은 일수 | 잔여 이용료 |
|---|---|---|---|---|---|
| BACKUP_PRO (선납 499,800원) | 2026-03-01 | 2026-06-30 | 365 | 243 | 332,743원 |
| BACKUP_BASIC (선납 193,800원) | 2027-03-01 | 2027-09-01 | 366 | 181 | 95,840원 |

## 이 문서로 답할 수 있는 질문

**Q. 남은 기간의 요금은 돌려받나요?**

A. 연간 결제라면 남은 기간의 선납금을 일 단위로 계산한 잔여 이용료에서 위약금을 뺀 금액을 돌려받습니다. 예를 들어 Backup Pro 연간 결제(499,800원)를 2026-03-01에 시작해 2026-06-30에 해지하면 잔여 이용료는 332,743원이고, 위약금 39,200원을 뺀 293,543원을 환불합니다. 월 결제는 남은 일수를 환불하지 않습니다.
