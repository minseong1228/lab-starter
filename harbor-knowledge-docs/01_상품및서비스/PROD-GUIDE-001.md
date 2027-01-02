---
document_id: PROD-GUIDE-001
title: Harbor Backup 사용자 가이드
document_type: user_guide
content: 'Harbor Backup 사용자 가이드. 주요 활용 질문: 초기 설정은 어떻게 하나요?'
source_url: https://www.harbor-software.example/docs/PROD-GUIDE-001
public_status: approved_public
effective_from: '2026-07-01'
effective_to: null
version: '1.0'
product_scope:
- HB-BACKUP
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
owner_team: 고객지원팀
confidentiality: public
status: active
checksum: sha256:88fe9da18faceb691c441b8775a2e3a2da8958f2dfd76743ad328367703c1f65
---

# Harbor Backup 사용자 가이드

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

제품 버전: Harbor Backup 앱 4.2

## 1. 가입
1. https://www.harbor-software.example/signup 에서 이메일로 가입합니다.
2. 14일 무료 체험은 결제수단 등록 없이 시작할 수 있습니다.

## 2. 초기 설정
1. 웹 콘솔에 로그인한 뒤 다운로드 메뉴에서 운영체제에 맞는 앱을 내려받습니다.
2. 앱을 설치하고 가입한 계정으로 로그인합니다.
3. 백업할 폴더를 선택합니다. 문서, 사진, 바탕화면이 기본으로 선택되어 있습니다.
4. 백업 일정을 정합니다. 기본값은 매일 02:00이며 최소 간격은 1시간입니다.
5. 첫 백업이 끝나면 콘솔의 백업 기록에서 결과를 확인합니다.

## 3. 사용
- 파일 복원: 콘솔 > 복원에서 날짜와 파일을 고르고 복원 위치를 선택합니다.
- 장치 추가: 새 장치에 앱을 설치하고 같은 계정으로 로그인합니다.

## 4. 오류 해결
| 증상 | 확인할 내용 |
|---|---|
| 백업이 시작되지 않음 | 앱 로그인 상태, 네트워크 연결, 일정 설정 확인 |
| 용량 초과 알림 | 콘솔 > 저장 용량에서 사용량 확인, 불필요한 버전 정리 또는 추가 용량 신청 |
| 복원 실패 | 복원 위치의 남은 공간 확인. 필요한 공간은 RESTORE-CAP-01 기준 |

## 이 문서로 답할 수 있는 질문

**Q. 초기 설정은 어떻게 하나요?**

A. 가입 후 웹 콘솔에서 운영체제에 맞는 앱을 내려받아 설치하고 로그인합니다. 그다음 백업할 폴더를 선택하고 백업 일정(기본 매일 02:00)을 정하면 됩니다. 첫 백업이 끝나면 콘솔의 백업 기록에서 결과를 확인하세요.
