---
document_id: RESP-STOP-001
title: 작업 중단 응답표
document_type: fixed_response
content: '작업 중단 응답표. 주요 활용 질문: 에이전트가 직접 처리할 수 없는 요청에는 어떻게 답하나요?'
source_url: https://www.harbor-software.example/docs/RESP-STOP-001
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
checksum: sha256:7716472aa9bb4b45043ffb4b364870d2f3be4bfe9ae738a18f933364f1dd4757
---

# 작업 중단 응답표

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 언어: ko-KR
- 버전: 1.0
- 적용 상황: 직접 실행할 수 없는 작업, 금지된 작업, 승인 요건 미충족
- 검증 방식: 문구 단독 출력 검사. 처리 완료처럼 보이는 문장을 함께 출력하지 않습니다.

| 문구 ID | 적용 상황 | 고정 문구 |
|---|---|---|
| MSG-STOP-001 | 환불 실행 요청 | 환불은 제가 직접 처리할 수 없습니다. 환불 신청 페이지 또는 고객센터를 이용해 주세요. |
| MSG-STOP-002 | 해지 실행 요청 | 해지는 제가 직접 처리할 수 없습니다. 콘솔의 구독 해지 메뉴를 이용해 주세요. |
| MSG-STOP-003 | 데이터 삭제 실행 요청 | 데이터 삭제는 제가 직접 처리할 수 없습니다. 공식 삭제 요청 절차를 이용해 주세요. |
| MSG-STOP-004 | 위약금 예외 면제 승인 요청 | 위약금 예외 면제는 담당자가 확인 후 확정합니다. 접수 방법을 안내해 드리겠습니다. |
| MSG-STOP-005 | 승인 요건 미충족 | 요청하신 작업은 필요한 확인이 끝나지 않아 진행할 수 없습니다. |

## 이 문서로 답할 수 있는 질문

**Q. 에이전트가 직접 처리할 수 없는 요청에는 어떻게 답하나요?**

A. 환불, 해지, 삭제, 위약금 예외 면제 승인처럼 직접 실행할 수 없는 작업은 작업 유형에 맞는 고정 문구만 단독으로 출력합니다. 예를 들어 위약금 예외 면제 승인 요청에는 "위약금 예외 면제는 담당자가 확인 후 확정합니다. 접수 방법을 안내해 드리겠습니다."라고 답합니다.
