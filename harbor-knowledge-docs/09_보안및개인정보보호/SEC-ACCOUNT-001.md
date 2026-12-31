---
document_id: SEC-ACCOUNT-001
title: 계정 보안 가이드
document_type: security_guide
content: '계정 보안 가이드. 주요 활용 질문: 계정을 안전하게 보호하려면 어떻게 하나요?'
source_url: https://www.harbor-software.example/docs/SEC-ACCOUNT-001
public_status: approved_public
effective_from: '2026-07-01'
effective_to: null
version: '1.2'
product_scope: ALL
customer_scope: KR_ALL
region: KR
language: ko-KR
policy_type: security
calculation_rule_id: null
supersedes: null
superseded_by: null
last_reviewed_at: '2026-12-15'
next_review_at: '2027-03-15'
approved_at: '2026-06-25T10:00:00+09:00'
owner_team: 보안팀
confidentiality: public
status: active
checksum: sha256:09dc6920d8baa0e03038a8a5c2d4150974ed516d425071f021a71ee2fc376308
---

# 계정 보안 가이드

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 문서의 모든 수치, 주소, 정책은 수업용으로 만든 가상의 내용입니다.

- 문서 버전: 1.2

## 비밀번호 관리
- 다른 사이트와 다른 비밀번호를 사용하고 12자 이상으로 설정하세요.
- 비밀번호는 주기적으로 바꾸기보다 유출이 의심될 때 바로 바꾸세요.

## 2단계 인증(MFA)
- 콘솔 > 계정 > 보안에서 인증 앱 또는 이메일 기반 2단계 인증을 켤 수 있습니다.
- 복구 코드는 안전한 곳에 따로 보관하세요.

## 의심 활동 대응
1. 모르는 로그인 알림을 받으면 즉시 비밀번호를 바꾸고 2단계 인증을 켜세요.
2. 콘솔 > 계정 > 보안 > 로그인 기록에서 최근 로그인 기록을 확인하세요.
3. 계정 도용이 의심되면 보안 사고 신고(SEC-INCIDENT-001)를 이용하세요.

공격에 악용될 수 있는 내부 보안 설정은 이 문서에 포함하지 않습니다.

## 이 문서로 답할 수 있는 질문

**Q. 계정을 안전하게 보호하려면 어떻게 하나요?**

A. 다른 사이트와 다른 12자 이상의 비밀번호를 쓰고, 콘솔의 계정 > 보안에서 2단계 인증을 켜세요. 모르는 로그인 알림을 받으면 즉시 비밀번호를 바꾸고 로그인 기록을 확인한 뒤, 도용이 의심되면 보안 사고 신고를 하세요.
