---
document_id: PROD-ADDON-001
title: 부가 서비스 안내서
document_type: addon_guide
content: '부가 서비스 안내서. 주요 활용 질문: 추가 백업 옵션을 신청할 수 있나요?'
source_url: https://www.harbor-software.example/docs/PROD-ADDON-001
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
checksum: sha256:fcb11badb4fdd43740eb7e4aa073265ffc9823d95f01ae623f5ca45798dfc02a
---

# 부가 서비스 안내서

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

| 부가 서비스 코드 | 이름 | 연결 상품 | 신청 조건 | 요금 (부가세 포함) | 해지 조건 |
|---|---|---|---|---|---|
| ADD-STORAGE-100 | 추가 백업 용량 100GB | HB-BACKUP Basic, Pro | 유료 요금제 이용 중 | 100GB당 월 3,000원, 최대 50개 | 언제든 해지 가능, 다음 결제일부터 미청구. 사용량이 줄어든 용량을 넘으면 먼저 파일을 정리해야 함 |
| ADD-ARCHIVE-365 | 장기 보관 아카이브 | HB-BACKUP Pro | Pro 이용 중 | 월 9,000원 (1TB 포함) | 언제든 해지 가능, 해지 후 30일 뒤 아카이브 데이터 삭제 |
| ADD-SUPPORT-PLUS | 우선 기술지원 | HB-BACKUP Pro, HB-DATAHUB | 유료 요금제 이용 중 | 월 20,000원 | 월 단위 해지, 위약금 없음 |
| ADD-SNAPSHOT-EXT | 스냅샷 보관 연장 | HB-DATAHUB Enterprise | Enterprise 이용 중 | 월 15,000원 | 월 단위 해지, 위약금 없음 |

- 신청 경로: 웹 콘솔 > 설정 > 부가 서비스 (https://console.harbor-software.example/addons)
- 부가 서비스 요금에는 연간 결제 할인과 프로모션 할인이 적용되지 않습니다.
- 중도 해지 위약금 계산의 기준 금액에는 부가 서비스 요금이 포함되지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 추가 백업 옵션을 신청할 수 있나요?**

A. 네. Harbor Backup 유료 요금제를 이용 중이면 웹 콘솔의 설정 > 부가 서비스에서 추가 백업 용량 100GB(ADD-STORAGE-100)를 100GB당 월 3,000원에 신청할 수 있고, 최대 5TB까지 추가할 수 있습니다. Pro 고객은 장기 보관 아카이브(ADD-ARCHIVE-365, 월 9,000원)도 신청할 수 있습니다.
