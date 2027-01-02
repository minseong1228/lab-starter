---
document_id: RESP-FOLLOW-001
title: 추가 질문 기준표
document_type: followup_policy
content: '추가 질문 기준표. 주요 활용 질문: 정보가 부족하면 무엇을 물어보나요?'
source_url: https://www.harbor-software.example/docs/RESP-FOLLOW-001
public_status: approved_public
effective_from: '2026-01-01'
effective_to: null
version: '1.0'
product_scope: ALL
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: conversation
calculation_rule_id: null
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 고객지원팀
confidentiality: public
status: active
checksum: sha256:1a2917053058690cea82beed058db05215ca5ac7ab4f2e732b5afa78ae1d0ac5
---

# 추가 질문 기준표

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 검증 방식: 불필요한 정보 요구 검사

| 질문 ID | 상황 | 최소 필수 질문 | 필수 필드 |
|---|---|---|---|
| FQ-001 | 요금 문의인데 요금제를 모름 | 어떤 요금제를 이용 중이거나 알아보고 계신가요? | plan |
| FQ-002 | 환불 문의인데 결제 주기와 결제일을 모름 | 월 결제인지 연간 결제인지, 결제일이 언제인지 알려 주시겠어요? | billing, term_start |
| FQ-003 | 위약금 문의인데 해지 예정일을 모름 | 해지를 원하시는 날짜를 알려 주시겠어요? | cancel_effective_date |
| FQ-004 | 복구 용량 문의인데 사용량을 모름 | 복원하려는 원본 데이터의 사용량을 알려 주시겠어요? | used |
| FQ-005 | 장애 문의인데 상품을 모름 | 어떤 상품에서 문제가 발생했나요? | plan |

- 답변에 필요하지 않은 정보는 묻지 않습니다.
- 비밀번호, 토큰, 카드 번호, 주민등록번호는 어떤 경우에도 묻지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 정보가 부족하면 무엇을 물어보나요?**

A. 답변에 꼭 필요한 최소 정보만 묻습니다. 예를 들어 위약금 문의인데 해지 예정일을 모르면 "해지를 원하시는 날짜를 알려 주시겠어요?"라고 묻습니다.
