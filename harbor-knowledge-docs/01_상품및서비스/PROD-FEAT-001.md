---
document_id: PROD-FEAT-001
title: 상품별 기능 안내서
document_type: feature_guide
content: '상품별 기능 안내서. 주요 활용 질문: 이 상품에서 백업을 지원하나요?'
source_url: https://www.harbor-software.example/docs/PROD-FEAT-001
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
policy_type: product
calculation_rule_id: null
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 제품기획팀
confidentiality: public
status: active
checksum: sha256:679243a6c9aac00f4d4fe185ece638fd082ecb8be88d6ebcf1d092a0799dc25b
---

# 상품별 기능 안내서

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

## Harbor Backup (HB-BACKUP)

| 기능 코드 | 기능 | 지원 범위 | 제공 방식 | 제한 |
|---|---|---|---|---|
| FT-BK-01 | 자동 백업 | PC, 서버 파일과 폴더 | 에이전트 설치 후 일정 지정 | 일정은 최소 1시간 간격 |
| FT-BK-02 | 클라우드 저장소 백업 | 주요 클라우드 드라이브 3종 | 계정 연결 | Basic은 1개 계정, Pro는 5개 계정 |
| FT-BK-03 | 파일 버전 보관 | 변경 전 파일 | 자동 | Basic 30일, Pro 180일 |
| FT-BK-04 | 파일 단위 복원과 전체 복원 | 백업된 모든 파일 | 웹 콘솔, 데스크톱 앱 | 복원 저장공간 산정은 RESTORE-CAP-01 |
| FT-BK-05 | 전송 및 저장 암호화 | 모든 데이터 | 기본 적용 | 고객이 끌 수 없음 |

## Harbor DataHub (HB-DATAHUB)

| 기능 코드 | 기능 | 지원 범위 | 제공 방식 | 제한 |
|---|---|---|---|---|
| FT-DH-01 | 자동 스냅샷 백업 | 워크스페이스 데이터 | 매일 1회 01:00~05:00(KST) 사이 자동 | 스냅샷 보관 Standard 7일, Enterprise 최대 30일 |
| FT-DH-02 | 스냅샷 복원 | 보관 중인 스냅샷 | 콘솔 | 복원 저장공간은 원본 사용량의 2배를 10GB 단위로 올림 |
| FT-DH-03 | 데이터셋 버전 관리 | 데이터셋 | 자동 | 없음 |
| FT-DH-04 | 역할 기반 접근권한 | Owner, Editor, Viewer | 콘솔 | 3개 역할만 제공 |
| FT-DH-05 | 실시간 임계치 알람 웹훅 | 해당 없음 | 미제공 | 현재 정책 검토 중(미확정)입니다 |

외부에 공지되지 않은 기능은 이 문서에 포함하지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 이 상품에서 백업을 지원하나요?**

A. 네. Harbor Backup은 자동 백업, 파일 버전 보관, 파일 단위 복원과 전체 복원을 지원합니다. Harbor DataHub도 매일 1회 자동 스냅샷 백업을 제공하며, 스냅샷 보관 기간은 Standard 7일, Enterprise 최대 30일입니다.
