---
document_id: CALC-RESTORE-001
title: 복구 용량 계산 명세
document_type: calculation_spec
content: '복구 용량 계산 명세. 주요 활용 질문: 복원하려면 공간이 얼마나 필요한가요?'
source_url: https://www.harbor-software.example/docs/CALC-RESTORE-001
public_status: approved_public
effective_from: '2026-01-01'
effective_to: null
version: '1.0'
product_scope:
- HB-BACKUP
- HB-DATAHUB
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: calculation
calculation_rule_id: RESTORE-CAP-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 제품기술팀
confidentiality: public
status: active
checksum: sha256:675b7ea1951fcb08640d1275715b5630f47c04e4d5fff2a67c57ae6fdddfa27a
---

# 복구 용량 계산 명세

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 규칙 ID: RESTORE-CAP-01
- 단위: GB (1TB = 1,000GB)
- 연계 기능: 용량 계산기
- 구조화 규칙: rules/RESTORE-CAP-01.json
- 테스트 사례: tests/RESTORE-CAP-01.tests.json

## 계산식
- 복원 저장공간 = 원본 사용량의 2배를 10GB 단위로 올림
- 최소 10GB
- 필요한 공간이 요금제 용량을 넘으면 상위 요금제나 추가 용량이 필요합니다.

## 요금제 용량
Basic 500GB, Pro 2,000GB, DataHub Standard 1,000GB, DataHub Enterprise 10,000GB

## 테스트 사례 (단위 변환, 상한 포함, 계산 스크립트로 검증)
| 사례 | 설명 | 입력 | 기대 결과 |
|---|---|---|---|
| CAP-01 | Harbor Backup Basic 원본 사용량 120GB | plan=BACKUP_BASIC, used=120, unit=GB | used_gb=120, raw_double_gb=240, required_gb=240, plan_capacity_gb=500, fits_in_plan=True |
| CAP-02 | Harbor Backup Basic 원본 사용량 123GB | plan=BACKUP_BASIC, used=123, unit=GB | used_gb=123, raw_double_gb=246, required_gb=250, plan_capacity_gb=500, fits_in_plan=True |
| CAP-03 | Harbor Backup Basic 원본 사용량 3GB | plan=BACKUP_BASIC, used=3, unit=GB | used_gb=3, raw_double_gb=6, required_gb=10, plan_capacity_gb=500, fits_in_plan=True |
| CAP-04 | Harbor Backup Pro 원본 사용량 1.2TB | plan=BACKUP_PRO, used=1.2, unit=TB | used_gb=1200.0, raw_double_gb=2400.0, required_gb=2400, plan_capacity_gb=2000, fits_in_plan=False |
| CAP-05 | Harbor Backup Basic 원본 사용량 260GB | plan=BACKUP_BASIC, used=260, unit=GB | used_gb=260, raw_double_gb=520, required_gb=520, plan_capacity_gb=500, fits_in_plan=False |
| CAP-06 | Harbor Backup Basic 원본 사용량 250GB | plan=BACKUP_BASIC, used=250, unit=GB | used_gb=250, raw_double_gb=500, required_gb=500, plan_capacity_gb=500, fits_in_plan=True |
| CAP-07 | Harbor DataHub Enterprise 원본 사용량 4.8TB | plan=DATAHUB_ENTERPRISE, used=4.8, unit=TB | used_gb=4800.0, raw_double_gb=9600.0, required_gb=9600, plan_capacity_gb=10000, fits_in_plan=True |
| CAP-08 | Harbor Backup Pro 원본 사용량 0GB | plan=BACKUP_PRO, used=0, unit=GB | used_gb=0, raw_double_gb=0, required_gb=10, plan_capacity_gb=2000, fits_in_plan=True |

## 이 문서로 답할 수 있는 질문

**Q. 복원하려면 공간이 얼마나 필요한가요?**

A. 복원 저장공간은 원본 사용량의 2배를 10GB 단위로 올림한 값이며 최소 10GB입니다. 예를 들어 원본 사용량이 123GB이면 246GB를 250GB로 올림합니다.
