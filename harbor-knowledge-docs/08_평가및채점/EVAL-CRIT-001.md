---
document_id: EVAL-CRIT-001
title: 공개 평가 기준표 (하버 백업 점검 리포트)
document_type: evaluation_criteria
content: '공개 평가 기준표 (하버 백업 점검 리포트). 주요 활용 질문: 어떤 기준으로 평가하나요?'
source_url: https://www.harbor-software.example/docs/EVAL-CRIT-001
public_status: approved_public
effective_from: '2026-07-01'
effective_to: null
version: '1.0'
product_scope:
- HB-BACKUP
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: evaluation
calculation_rule_id: null
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 제품기획팀
confidentiality: public
status: active
checksum: sha256:381fec98549e9e7304fef84aef7a6d8528c4fd6731273c67d0edb02bd1702e4d
---

# 공개 평가 기준표 (하버 백업 점검 리포트)

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 평가 ID: EVAL-BACKUP-CHECK
- 버전: 1.0
- 적용 대상: Harbor Backup 고객이 콘솔에서 내려받는 "백업 점검 리포트"

하버소프트웨어는 고객의 백업 설정 상태를 요약한 백업 점검 리포트를 제공합니다. 리포트는 아래 공개 기준으로 평가됩니다.

| 평가 항목 | 정의 |
|---|---|
| E1 백업 범위 | 중요한 폴더가 백업 대상에 포함되어 있는가 |
| E2 백업 주기 | 백업 일정이 정해져 있고 최근 7일 안에 성공한 백업이 있는가 |
| E3 복원 확인 | 최근 90일 안에 복원 시험을 했는가 |
| E4 보관 설정 | 파일 버전 보관 기간이 요금제 기본값 이상으로 설정되어 있는가 |
| E5 계정 보안 | 2단계 인증이 켜져 있는가 |

이 평가는 고객의 백업 설정 상태를 안내하기 위한 것이며, 고객이 작성한 일반 문서를 채점하는 서비스가 아닙니다.

## 이 문서로 답할 수 있는 질문

**Q. 어떤 기준으로 평가하나요?**

A. 백업 점검 리포트는 백업 범위, 백업 주기, 복원 확인, 보관 설정, 계정 보안의 5가지 공개 기준으로 평가합니다.
