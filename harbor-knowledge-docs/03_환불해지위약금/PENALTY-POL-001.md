---
document_id: PENALTY-POL-001
title: 위약금 정책
document_type: penalty_policy
content: '위약금 정책. 주요 활용 질문: 중도 해지하면 위약금이 있나요?'
source_url: https://www.harbor-software.example/docs/PENALTY-POL-001
public_status: approved_public
effective_from: '2026-07-01'
effective_to: null
version: '1.2'
product_scope:
- BACKUP_BASIC
- BACKUP_PRO
- DATAHUB_STANDARD
- DATAHUB_ENTERPRISE
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: penalty
calculation_rule_id: PENALTY-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 고객정책팀
confidentiality: public
status: active
checksum: sha256:f184e6b9d70a4722816b64edd15bdc0881d477a5628a2cdefbbc4ab66c783d52
---

# 위약금 정책

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 정책 ID: PENALTY-POL-001
- 계산 규칙 ID: PENALTY-KR-01

## 위약금 발생 조건
- 연간 결제(12개월 선결제) 약정 기간 중간에 고객 사정으로 해지하면 위약금이 발생합니다.
- 월 결제 고객은 약정이 없으므로 위약금이 없습니다.

## 계산 기준
- 계약 해지 시 위약금은 남은 계약 기간 월 요금의 10%로 계산합니다.
- 기준 월 요금은 할인 전 월 정가이며, 부가 서비스 요금은 포함하지 않습니다.
- 남은 계약 기간(월)은 해지 효력일이 속한 계약월의 남은 일수를 비율로 계산해 더합니다.
- 위약금 = 월 정가 x 남은 계약 기간(월) x 10%. 원 미만은 절사합니다.
- 계산 근거는 계약서 조항과 해지 신청일을 함께 안내합니다.
- 금액이 확정되지 않은 경우 예상 범위로 안내하고 확정 금액은 담당자 확인 후 전달합니다.

## 예시
| 요금제 | 약정 시작 | 해지 효력일 | 남은 계약 기간(월) | 위약금 |
|---|---|---|---|---|
| BACKUP_PRO (월 49,000원) | 2026-03-01 | 2026-06-30 | 8 | 39,200원 |
| BACKUP_PRO (월 49,000원) | 2026-03-01 | 2026-07-15 | 약 7.52 | 36,829원 |
| BACKUP_BASIC (월 19,000원) | 2027-03-01 | 2027-09-01 | 약 5.97 | 11,336원 |

## 면제 조건
- 결제 후 7일 이내 청약 철회 (EX-01)
- 회사 귀책 중대 장애 (EX-02)
- 약관 변경에 동의하지 않아 해지 (EX-03)
- 무료 체험 기간 취소 (EX-04)
- 위약금 예외 면제는 공개된 예외 기준에 해당하는지 담당자가 확인한 뒤 사람이 확정합니다.

## 이 문서로 답할 수 있는 질문

**Q. 중도 해지하면 위약금이 있나요?**

A. 연간 결제 약정 중간에 해지하면 위약금이 있습니다. 위약금은 남은 계약 기간 월 요금의 10%이며, 예를 들어 Backup Pro(월 49,000원)를 약정 시작 4개월 뒤인 계약월 말일에 해지하면 남은 8개월 x 49,000원 x 10% = 39,200원입니다. 월 결제 고객은 위약금이 없습니다.
