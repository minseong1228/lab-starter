---
document_id: DATA-RET-001
title: 데이터 보관·삭제 정책
document_type: data_retention
content: '데이터 보관·삭제 정책. 주요 활용 질문: 해지하면 데이터가 바로 삭제되나요?'
source_url: https://www.harbor-software.example/docs/DATA-RET-001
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
policy_type: data_retention
calculation_rule_id: null
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 서비스운영팀
confidentiality: public
status: active
checksum: sha256:9e101f4b15bfce52dfc0cd5639904e3f8bd793b28311fdf3bd437898f3bdd18e
---

# 데이터 보관·삭제 정책

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

| 데이터 유형 | 보관 기간 | 삭제 절차 |
|---|---|---|
| 백업 파일과 파일 버전 | 이용 종료일 뒤 30일 | 30일 동안 내려받기 가능, 이후 30일 안에 백업 사본까지 완전 삭제 |
| DataHub 워크스페이스 데이터 | 이용 종료일 뒤 30일 | 위와 같음 |
| 스냅샷 | 요금제별 보관 기간 (Standard 7일, Enterprise 최대 30일) | 보관 기간이 지나면 자동 삭제 |
| 장기 보관 아카이브 | 부가 서비스 해지 후 30일 | 이후 삭제 |
| 결제 기록 | 5년 | 법정 보유 기간 뒤 삭제 |

- 보관 기간 30일 안에는 콘솔에서 데이터를 내려받거나 서비스를 다시 시작할 수 있습니다.
- 고객이 즉시 삭제를 요청하면 본인 확인 후 처리합니다. (CS-DELETE-001)
- 미납으로 이용이 정지된 경우에도 정지일부터 유예 기간이 지난 뒤 삭제됩니다.

## 이 문서로 답할 수 있는 질문

**Q. 해지하면 데이터가 바로 삭제되나요?**

A. 아니요. 해지하면 이용 종료일 뒤 30일 동안 백업 파일과 워크스페이스 데이터를 보관하며, 이 기간에는 데이터를 내려받을 수 있습니다. 30일이 지나면 이후 30일 안에 백업 사본까지 완전히 삭제합니다.
