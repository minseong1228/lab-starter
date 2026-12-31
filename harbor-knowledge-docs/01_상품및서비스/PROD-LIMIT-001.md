---
document_id: PROD-LIMIT-001
title: 서비스 제한사항
document_type: service_limits
content: '서비스 제한사항. 주요 활용 질문: 최대 용량은 얼마인가요?'
source_url: https://www.harbor-software.example/docs/PROD-LIMIT-001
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
checksum: sha256:7033aaa14c33f0f0f59345e209d2c52bdeeded1416ae099da32c1f229cd466fc
---

# 서비스 제한사항

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

| 상품 코드 | 제한 유형 | 내용 |
|---|---|---|
| HB-BACKUP | 용량 | Basic 500GB, Pro 2TB. 추가 용량은 100GB당 월 3,000원, 최대 5TB까지 추가 가능 |
| HB-BACKUP | 파일 크기 | 파일 1개 최대 500GB |
| HB-BACKUP | 장치 수 | Basic 3대, Pro 10대 |
| HB-BACKUP | 미지원 기능 | 운영체제 전체 이미지 백업(베어메탈 백업)은 지원하지 않음 |
| HB-DATAHUB | 용량 | Standard 1TB, Enterprise 10TB |
| HB-DATAHUB | 호환성 | Enterprise에서 Standard로 다운그레이드 불가 |
| HB-DATAHUB | 미지원 기능 | 실시간 임계치 알람 웹훅은 미제공, 현재 정책 검토 중(미확정)입니다 |

예외 조건: 추가 용량을 포함해도 Harbor Backup의 최대 용량은 7TB(Pro 2TB + 추가 5TB)입니다. 그 이상은 별도 상담이 필요하며 확정된 제공 조건은 공개되어 있지 않습니다.
보안상 공개할 수 없는 내부 제한값은 이 문서에 포함하지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 최대 용량은 얼마인가요?**

A. Harbor Backup은 Basic 500GB, Pro 2TB가 기본 용량이며, 추가 용량을 최대 5TB까지 더할 수 있어 Pro 기준 최대 7TB입니다. Harbor DataHub는 Standard 1TB, Enterprise 10TB입니다.
