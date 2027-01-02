---
document_id: CALC-REMAIN-001
title: 잔여 이용료 계산 명세
document_type: calculation_spec
content: '잔여 이용료 계산 명세. 주요 활용 질문: 잔여 이용료는 어떻게 계산하나요?'
source_url: https://www.harbor-software.example/docs/CALC-REMAIN-001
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
policy_type: refund
calculation_rule_id: REMAIN-KR-01
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 빌링팀
confidentiality: public
status: active
checksum: sha256:c7909797b0fca2ddaa2b9e48a6c1680171c878960e79d1235de6027a094042ab
---

# 잔여 이용료 계산 명세

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 규칙 ID: REMAIN-KR-01
- 시행일: 2026-07-01
- 연계 기능: 잔여 이용료 계산기
- 구조화 규칙: rules/REMAIN-KR-01.json
- 테스트 사례: tests/REMAIN-KR-01.tests.json

## 계산식
- 잔여 이용료 = 연간 선납액 x 남은 일수 / 약정 전체 일수 (원 미만 절사)
- 약정 전체 일수: 약정 시작일부터 약정 종료일까지 포함 일수. 윤년이 포함되면 366일
- 남은 일수: 해지 효력일 다음 날부터 약정 종료일까지
- 약정 종료일: 시작일에 12개월을 더한 날의 전날. 월말 시작은 해당 월 말일로 맞춤
- 해지 효력일이 약정 기간 밖이면 계산하지 않고 오류 코드 CALC_E005를 반환

## 테스트 사례 (윤년, 월말 포함, 계산 스크립트로 검증)
| 사례 | 설명 | 입력 | 기대 결과 |
|---|---|---|---|
| REM-01 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 해지 효력일 2026-06-30 | plan=BACKUP_PRO, term_start=2026-03-01, cancel_effective_date=2026-06-30 | term_end=2027-02-28, total_days=365, used_days=122, remaining_days=243, prepaid_krw=499800, remaining_fee_krw=332743 |
| REM-02 | Harbor Backup Basic 연간 결제, 시작 2027-03-01, 해지 효력일 2027-09-01 | plan=BACKUP_BASIC, term_start=2027-03-01, cancel_effective_date=2027-09-01 | term_end=2028-02-29, total_days=366, used_days=185, remaining_days=181, prepaid_krw=193800, remaining_fee_krw=95840 |
| REM-03 | Harbor Backup Pro 연간 결제, 시작 2028-02-29, 해지 효력일 2028-08-31 | plan=BACKUP_PRO, term_start=2028-02-29, cancel_effective_date=2028-08-31 | term_end=2029-02-27, total_days=365, used_days=185, remaining_days=180, prepaid_krw=499800, remaining_fee_krw=246476 |
| REM-04 | Harbor DataHub Standard 연간 결제, 시작 2026-01-31, 해지 효력일 2026-02-28 | plan=DATAHUB_STANDARD, term_start=2026-01-31, cancel_effective_date=2026-02-28 | term_end=2027-01-30, total_days=365, used_days=29, remaining_days=336, prepaid_krw=397800, remaining_fee_krw=366193 |
| REM-05 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 해지 효력일 2027-02-28 | plan=BACKUP_PRO, term_start=2026-03-01, cancel_effective_date=2027-02-28 | term_end=2027-02-28, total_days=365, used_days=365, remaining_days=0, prepaid_krw=499800, remaining_fee_krw=0 |
| REM-06 | Harbor Backup Basic 연간 결제, 시작 2026-07-01, 해지 효력일 2026-07-01 | plan=BACKUP_BASIC, term_start=2026-07-01, cancel_effective_date=2026-07-01 | term_end=2027-06-30, total_days=365, used_days=1, remaining_days=364, prepaid_krw=193800, remaining_fee_krw=193269 |
| REM-07 | Harbor Backup Pro 연간 결제, 시작 2026-03-01, 해지 효력일 2027-03-01 | plan=BACKUP_PRO, term_start=2026-03-01, cancel_effective_date=2027-03-01 | error=CALC_E005 |

## 이 문서로 답할 수 있는 질문

**Q. 잔여 이용료는 어떻게 계산하나요?**

A. 잔여 이용료는 연간 선납액 x 남은 일수 / 약정 전체 일수로 계산하고 원 미만은 절사합니다. 예를 들어 Backup Pro 연간 선납 499,800원, 2026-03-01 시작, 2026-06-30 해지라면 499,800원 x 243 / 365 = 332,743원입니다.
