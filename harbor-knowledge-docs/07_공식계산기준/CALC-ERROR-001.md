---
document_id: CALC-ERROR-001
title: 계산 예외 코드표
document_type: calculation_error
content: '계산 예외 코드표. 주요 활용 질문: 계산이 안 되면 어떻게 안내하나요?'
source_url: https://www.harbor-software.example/docs/CALC-ERROR-001
public_status: approved_public
effective_from: '2026-01-01'
effective_to: null
version: '1.0'
product_scope: ALL
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: calculation
calculation_rule_id: null
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:17bd2b0318e3cd6770361bf1134596ec5c62ecfa55f830cb7826597dc85e4b5c
---

# 계산 예외 코드표

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 연계 기능: 오류 처리 기능
- 구조화 정의: rules/CALC-ERROR-001.json

| 오류 코드 | 상황 | 고정 응답 문구 ID |
|---|---|---|
| CALC_E001 | 필수 입력값 누락 | MSG-CALC-001 |
| CALC_E002 | 입력 형식 오류 | MSG-CALC-002 |
| CALC_E003 | 입력값이 허용 범위 밖 | MSG-CALC-002 |
| CALC_E004 | 적용할 규칙을 찾을 수 없음 (자료 부족) | MSG-CALC-003 |
| CALC_E005 | 기간 오류 (해지일이 시작일보다 앞서거나 약정 기간 밖) | MSG-CALC-004 |
| CALC_E006 | 규칙 충돌 (서로 다른 버전의 규칙이 동시에 유효) | MSG-CALC-005 |
| CALC_E007 | 계산기 사용 불가 | MSG-CALC-006 |
| CALC_E008 | 지원하지 않는 통화 | MSG-CALC-002 |

- 오류가 나면 계산 결과를 추정하지 않고 연결된 고정 응답만 출력합니다.
- 내부 오류 상세(스택 정보, 시스템 이름)는 고객에게 노출하지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 계산이 안 되면 어떻게 안내하나요?**

A. 계산에 필요한 정보가 부족하거나 규칙을 적용할 수 없으면 금액을 추정하지 않고, 오류 코드에 연결된 고정 응답을 안내합니다. 예를 들어 필수 입력값이 빠지면 CALC_E001로 분류하고 MSG-CALC-001 문구를 안내합니다.
