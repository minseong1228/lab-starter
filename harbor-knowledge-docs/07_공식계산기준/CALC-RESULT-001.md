---
document_id: CALC-RESULT-001
title: 계산 결과 정의서
document_type: calculation_io
content: '계산 결과 정의서. 주요 활용 질문: 계산 결과는 어떻게 표시하나요?'
source_url: https://www.harbor-software.example/docs/CALC-RESULT-001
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
checksum: sha256:a310789184dcc0b4df25f8559c08050c889b092a1dc1559037cc41a7834f611b
---

# 계산 결과 정의서

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 연계 기능: 모든 계산기
- 구조화 정의: rules/CALC-RESULT-001.json

| 결과 코드 | 의미 | 통화·단위 |
|---|---|---|
| OK | 계산 성공 | KRW 또는 GB |
| CALC_E001 ~ CALC_E008 | 계산 실패 (CALC-ERROR-001) | 없음 |

## 결과 항목
- final_value: 최종값
- currency_or_unit: KRW 또는 GB
- basis: 사용한 규칙 ID, 문서 ID, 버전
- steps: 중간 계산 단계
- error_code: 실패 시 오류 코드

## 표시 방식
- 금액은 천 단위 쉼표와 "원"을 붙여 표시합니다. 예: 39,200원
- 결과에는 근거 문서와 규칙 ID를 함께 표시합니다.
- 계산에 실패하면 최종값을 비우고 오류 코드에 연결된 고정 응답만 표시합니다.
- 근거 없는 추정값은 반환하지 않으며, 계산기 결과를 사람이 고쳐 쓰지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 계산 결과는 어떻게 표시하나요?**

A. 계산 결과는 최종 금액과 함께 사용한 규칙 ID, 근거 문서, 중간 단계를 표시합니다. 계산에 실패하면 금액을 표시하지 않고 오류 코드에 연결된 고정 응답만 안내하며, 근거 없는 추정값은 제공하지 않습니다.
