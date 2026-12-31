---
document_id: RESP-CLASS-001
title: 문의 유형 분류표
document_type: intent_classification
content: '문의 유형 분류표. 주요 활용 질문: 문의는 어떤 유형으로 나누나요?'
source_url: https://www.harbor-software.example/docs/RESP-CLASS-001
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
checksum: sha256:f0ea50c1ba2f67b1af0af3188d623671e6756334b5216b7a5eaff421ccb23b65
---

# 문의 유형 분류표

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 검증 방식: 분류 정확도 테스트 (아래 예시 문장으로 확인)

| 분류 코드 | 우선순위 | 분류 | 대표 표현 | 연결 접수 경로 |
|---|---|---|---|---|
| INT-SEC | 1 | 보안 | 계정 탈취, 피싱, 모르는 로그인 | SEC-INCIDENT-001 |
| INT-INCIDENT | 2 | 장애 | 서비스 중단, 접속 불가, 점검 | STATUS-PAGE-001, CS-URGENT-001 |
| INT-REFUND | 3 | 환불·해지 | 환불, 해지, 위약금 | CS-REFUND-REQ-001 |
| INT-BILLING | 4 | 결제 | 결제 오류, 청구, 영수증, 할인 | CS-ROUTE-001 |
| INT-PRIVACY | 5 | 개인정보 | 개인정보 삭제, 열람 | SEC-PRIVACY-REQ-001 |
| INT-PRODUCT | 6 | 상품 | 기능, 요금제, 용량, 지원 환경 | PROD-LIST-001 |
| INT-ACCOUNT | 7 | 계정 | 비밀번호 재설정, 이메일 변경 | CS-ROUTE-001 |
| INT-EVAL | 8 | 평가 | 백업 점검 리포트 | EVAL-SCOPE-001 |
| INT-OTHER | 9 | 기타 | 위에 해당하지 않음 | CS-CENTER-001 |

우선순위 숫자가 작을수록 먼저 판단합니다. 한 문의가 여러 분류에 해당하면 우선순위가 높은 분류를 따릅니다.

## 분류 테스트 예시
| 문장 | 기대 분류 |
|---|---|
| 계정이 탈취된 것 같습니다. | INT-SEC |
| 서비스 전체가 중단됐습니다. | INT-INCIDENT |
| 중도 해지하면 위약금이 있나요? | INT-REFUND |
| 결제 오류는 어디에 문의하나요? | INT-BILLING |
| Basic과 Pro의 차이는 무엇인가요? | INT-PRODUCT |

## 이 문서로 답할 수 있는 질문

**Q. 문의는 어떤 유형으로 나누나요?**

A. 문의는 보안, 장애, 환불·해지, 결제, 개인정보, 상품, 계정, 평가, 기타로 나누며, 보안과 장애를 먼저 판단합니다.
