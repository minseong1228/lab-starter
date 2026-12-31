---
document_id: PROD-PLAN-001
title: 요금제 비교표
document_type: plan_comparison
content: '요금제 비교표. 주요 활용 질문: Basic과 Pro의 차이는 무엇인가요?'
source_url: https://www.harbor-software.example/docs/PROD-PLAN-001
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
checksum: sha256:3c2b149f9495444090492bf44797a255dbbe46f4c620b50980f0b2325ddadc2c
---

# 요금제 비교표

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

## Harbor Backup

| 항목 | Basic (BACKUP_BASIC) | Pro (BACKUP_PRO) |
|---|---|---|
| 저장 용량 | 500GB | 2TB (2,000GB) |
| 백업 대상 장치 | 3대 | 10대 |
| 사용자 계정 | 3명 | 10명 |
| 클라우드 저장소 연결 | 1개 | 5개 |
| 파일 버전 보관 | 30일 | 180일 |
| 랜섬웨어 이상 탐지 | 미제공 | 제공 |
| 기술지원 | 이메일, 웹 문의 | 이메일, 웹 문의, 전화 |
| 월 이용료 (부가세 포함) | 19,000원 | 49,000원 |

## Harbor DataHub

| 항목 | Standard (DATAHUB_STANDARD) | Enterprise (DATAHUB_ENTERPRISE) |
|---|---|---|
| 구성 | 단일 인스턴스 | 고가용성 클러스터 (3노드 이상 홀수) |
| 저장 용량 | 1TB | 10TB |
| 스냅샷 보관 | 7일 | 최대 30일 |
| 월 이용료 (부가세 포함) | 39,000원 | 129,000원 |

- Enterprise에서 Standard로의 다운그레이드는 콘솔에서 지원하지 않습니다.
- 대상 고객: 공개 판매 요금제이며 모든 고객이 선택할 수 있습니다.

## 이 문서로 답할 수 있는 질문

**Q. Basic과 Pro의 차이는 무엇인가요?**

A. Harbor Backup Basic은 월 19,000원에 500GB, 장치 3대, 사용자 3명, 파일 버전 30일 보관을 제공합니다. Pro는 월 49,000원에 2TB, 장치 10대, 사용자 10명, 파일 버전 180일 보관과 랜섬웨어 이상 탐지, 전화 기술지원을 제공합니다.
