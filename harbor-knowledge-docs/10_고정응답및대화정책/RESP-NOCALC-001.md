---
document_id: RESP-NOCALC-001
title: 계산 불가 응답표
document_type: fixed_response
content: '계산 불가 응답표. 주요 활용 질문: 계산을 할 수 없으면 어떻게 답하나요?'
source_url: https://www.harbor-software.example/docs/RESP-NOCALC-001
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
checksum: sha256:5b69bf8aa9cd25fc8d124e086a3ac74b479367b0354fe565c8735d43c78208f3
---

# 계산 불가 응답표

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 언어: ko-KR
- 버전: 1.0
- 적용 상황: 계산 조건 부족 또는 계산기 사용 불가
- 검증 방식: 부연 설명 미출력 검사. 고정 문구만 출력하고 추정 금액을 덧붙이지 않습니다.

| 문구 ID | 적용 상황 | 고정 문구 |
|---|---|---|
| MSG-CALC-001 | CALC_E001 필수 입력값 누락 | 계산에 필요한 정보가 부족하여 계산할 수 없습니다. |
| MSG-CALC-002 | CALC_E002, CALC_E003, CALC_E008 입력 형식·범위·통화 오류 | 입력값을 확인할 수 없어 계산할 수 없습니다. |
| MSG-CALC-003 | CALC_E004 적용 규칙 없음 | 공식 계산 기준을 확인할 수 없어 계산할 수 없습니다. |
| MSG-CALC-004 | CALC_E005 기간 오류 | 입력한 기간을 확인할 수 없어 계산할 수 없습니다. |
| MSG-CALC-005 | CALC_E006 규칙 충돌 | 적용할 계산 기준이 하나로 확인되지 않아 계산할 수 없습니다. |
| MSG-CALC-006 | CALC_E007 계산기 사용 불가 | 현재 공식 계산을 진행할 수 없습니다. 잠시 후 다시 시도해 주세요. |

오류 코드와 문구의 연결은 CALC-ERROR-001을 따릅니다.

## 이 문서로 답할 수 있는 질문

**Q. 계산을 할 수 없으면 어떻게 답하나요?**

A. 계산 조건이 부족하면 오류 코드에 연결된 고정 문구만 출력합니다. 예를 들어 필수 입력값이 빠지면 "계산에 필요한 정보가 부족하여 계산할 수 없습니다."라고만 답하고 추정 금액을 덧붙이지 않습니다.
