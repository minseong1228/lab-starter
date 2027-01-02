---
document_id: PRICE-BILL-001
title: 요금제별 과금 기준
document_type: billing_basis
content: '요금제별 과금 기준. 주요 활용 질문: 사용자 수에 따라 요금이 달라지나요?'
source_url: https://www.harbor-software.example/docs/PRICE-BILL-001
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
policy_type: pricing
calculation_rule_id: null
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:8b7822aaa0be6d355ea39d1a00798c2e0f67caa686648299927c5080bb1dcbc2
---

# 요금제별 과금 기준

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

| 요금제 코드 | 과금 단위 | 포함 범위 | 초과 시 |
|---|---|---|---|
| BACKUP_BASIC | 요금제 1개당 정액 (월 또는 연) | 사용자 3명, 장치 3대, 500GB | 추가 용량 100GB당 월 3,000원 |
| BACKUP_PRO | 요금제 1개당 정액 (월 또는 연) | 사용자 10명, 장치 10대, 2TB | 추가 용량 100GB당 월 3,000원 |
| DATAHUB_STANDARD | 워크스페이스 1개당 정액 | 사용자 10명, 1TB | 별도 추가 과금 없음, 용량 초과 시 업로드 제한 |
| DATAHUB_ENTERPRISE | 워크스페이스 1개당 정액 | 사용자 수 제한 없음, 10TB | 별도 추가 과금 없음, 용량 초과 시 업로드 제한 |

- Harbor Backup과 Harbor DataHub는 요금제별 정액이며, 포함 인원 안에서는 사용자 수에 따라 요금이 달라지지 않습니다.
- 포함 인원을 넘기려면 상위 요금제로 변경해야 합니다.
- 월 중간에 가입한 첫 달은 일할 계산합니다. (PRICE-PRORATE-001)

## 이 문서로 답할 수 있는 질문

**Q. 사용자 수에 따라 요금이 달라지나요?**

A. 아니요. 모든 요금제는 요금제 1개당 정액이며, 포함 인원(Basic 3명, Pro 10명, DataHub Standard 10명) 안에서는 사용자 수가 늘어도 요금이 달라지지 않습니다. 포함 인원을 넘기려면 상위 요금제로 변경해야 합니다.
