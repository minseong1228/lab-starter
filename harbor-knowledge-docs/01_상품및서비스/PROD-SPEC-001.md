---
document_id: PROD-SPEC-001
title: 기술 사양서
document_type: technical_spec
content: '기술 사양서. 주요 활용 질문: 어떤 환경에서 사용할 수 있나요?'
source_url: https://www.harbor-software.example/docs/PROD-SPEC-001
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
owner_team: 제품기술팀
confidentiality: public
status: active
checksum: sha256:be556edc4805cd3de81595457d665d87812a597317660def21f3bc3833d0080c
---

# 기술 사양서

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

서비스 버전: Harbor Backup 앱 4.2, Harbor DataHub 2.4

| 환경 분류 | 지원 범위 |
|---|---|
| 데스크톱 운영체제 | Windows 10 이상, macOS 12 이상, Ubuntu 22.04 LTS 이상 |
| 서버 운영체제 | Windows Server 2019 이상, Ubuntu 20.04 LTS 이상, Rocky Linux 8 이상 |
| 모바일 | iOS 16 이상, Android 11 이상 (복원과 조회만 가능) |
| 웹 브라우저 | Chrome, Edge, Firefox, Safari 최신 2개 버전 |
| 백업 파일 형식 | 모든 파일 형식. 단, 운영체제 임시 파일과 캐시 폴더는 기본 제외 |
| 프로토콜 | HTTPS(TLS 1.2 이상), 에이전트 전송 포트 443 |
| 최소 사양 (데스크톱) | CPU 2코어, 메모리 4GB, 설치 공간 500MB |
| 네트워크 | 업로드 5Mbps 이상 권장 |

32비트 운영체제와 Windows 8.1 이하, macOS 11 이하는 지원하지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 어떤 환경에서 사용할 수 있나요?**

A. Harbor Backup 데스크톱 앱은 Windows 10 이상, macOS 12 이상, Ubuntu 22.04 LTS 이상에서 사용할 수 있습니다. 웹 콘솔은 Chrome, Edge, Firefox, Safari 최신 2개 버전을 지원하고, 모바일 앱은 iOS 16 이상과 Android 11 이상에서 복원과 조회를 지원합니다. 최소 사양은 CPU 2코어, 메모리 4GB입니다.
