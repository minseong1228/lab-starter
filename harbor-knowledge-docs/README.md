# 하버소프트웨어 고객지원 지식 문서 묶음 (교육용 예시 데이터)

> 교육용 예시 데이터입니다. 하버소프트웨어와 이 묶음의 모든 수치, 주소, 정책은 12/31 수업용으로 만든 가상의 내용입니다. 주소는 모두 가상 도메인(harbor-software.example)을 씁니다.

이 묶음은 12/31 교안에서 만드는 "하버소프트웨어 고객 응대 도우미"가 근거로 삼을 지식 데이터를, 지식 데이터 구축 명세(SPEC.md)의 문서 목록대로 만든 것입니다. 명세 1~10절의 문서 행마다 Markdown 파일 1개를 두었고, 모든 문서에는 명세 11절의 공통 메타데이터 24개 필드가 YAML front matter로 들어 있습니다.

## 에이전트 등급과의 관계

- 01~10 폴더의 문서는 12/31 교안의 **PUBLIC_CS 등급**(고객에게 인용 가능)에 해당합니다.
- excluded/ 폴더의 문서는 **INTERNAL_OPS 등급**이거나 폐기, 미승인, 출처 누락 문서입니다. 교안의 지시문처럼 인용하거나 근거로 쓰면 안 되는 문서입니다.
- 위약금 기준은 agent-starter의 docs/public_cs_sample.md와 같습니다. "계약 해지 시 위약금은 남은 계약 기간 월 요금의 10%로 계산합니다."

## 폴더 구조

| 경로 | 내용 | 문서 수 |
|---|---|---|
| README.md | 이 안내 | |
| SPEC.md | 지식 데이터 구축 명세 원문 (1~13절) | |
| metadata_index.csv | 모든 문서의 메타데이터 목록 (UTF-8 BOM, Excel에서 바로 열림) | 89행 |
| metadata_index.jsonl | 같은 목록의 JSONL | 89행 |
| 01_상품및서비스/ | 명세 1절 | 9 |
| 02_가격및할인/ | 명세 2절 | 8 |
| 03_환불해지위약금/ | 명세 3절 | 9 |
| 04_약관및계약/ | 명세 4절 | 9 |
| 05_고객지원및업무접수/ | 명세 5절 | 9 |
| 06_서비스상태및장애공지/ | 명세 6절 | 6 |
| 07_공식계산기준/ | 명세 7절 문서 10개, rules/ 구조화 규칙과 정의 11개, tests/ 테스트 사례 8개, verify_calculations.py | 10 |
| 08_평가및채점/ | 명세 8절 | 5 |
| 09_보안및개인정보보호/ | 명세 9절 | 5 |
| 10_고정응답및대화정책/ | 명세 10절 문서 7개, fixed_responses.json | 7 |
| 11_메타데이터스키마/ | 명세 11절 공통 메타데이터의 JSON Schema | |
| excluded/ | 명세 12절 등록 제외 대상 예시 12개 | 12 |

파일 이름은 document_id 기반의 영문, 숫자, 하이픈으로만 지었습니다. 한국어 제목은 각 파일의 front matter와 본문에 있습니다.

## 문서 형식

각 문서는 아래 모양입니다.

    ---
    document_id: PENALTY-POL-001
    title: 위약금 정책
    ... (11절의 24개 필드)
    checksum: sha256:...
    ---

    # 위약금 정책
    (본문)
    ## 이 문서로 답할 수 있는 질문
    (명세의 주요 활용 질문과 이 문서로 답할 수 있는 답)

- content 필드는 본문 요약입니다. 본문 전체는 front matter 뒤의 Markdown입니다.
- checksum은 front matter 뒤 본문(UTF-8, 앞의 빈 줄 포함)의 SHA-256입니다.
- 날짜는 YYYY-MM-DD, 승인 시각은 +09:00 기준입니다.
- 해당 없는 조건부 필드는 null입니다.

## 검색 대상 판정 규칙

가장 중요한 관리 원칙은 모든 문서에 **공개 승인 상태, 효력 기간, 버전, 공식 출처, 적용 대상**을 부여하는 것입니다. 이 중 하나라도 확인되지 않는 문서는 챗봇의 검색 대상에서 제외해야 합니다.

이 묶음에서는 아래를 모두 만족해야 검색 대상(indexable)으로 봅니다. 기준일은 2026-12-31입니다.

1. public_status = approved_public 이고 approved_at 이 있음
2. effective_from 이 있고, 기준일이 effective_from ~ effective_to 안에 있음
3. version 이 있음
4. source_url 이 있음
5. product_scope 와 customer_scope 가 있음
6. status = active 이고 confidentiality = public

metadata_index의 indexable 열과 exclusion_reasons 열에 판정 결과가 있습니다. 01~10 폴더의 77개 문서는 모두 검색 대상이고, excluded/ 의 12개 문서는 모두 제외됩니다.

## excluded/ 폴더

excluded/ 는 필터링을 보여 주기 위한 예시입니다. **파일 검색 도구나 지식 저장소에 올리지 마세요.** 각 파일에는 indexable: false, exclusion_reason_code, exclusion_reason, use_instead(대신 쓸 공개 자료)가 들어 있습니다.

| 파일 | 제외 이유 |
|---|---|
| EXCL-WIKI-001 | 사내 위키 |
| EXCL-CODE-001 | 소스 코드 및 저장소 문서 |
| EXCL-TICKET-001 | 내부 작업 티켓 |
| EXCL-POSTMORTEM-001 | 내부 장애 분석서 |
| EXCL-DEPLOY-001 | 배포·테스트 문서 |
| EXCL-STAFF-001 | 임직원 명부 |
| EXCL-SECRET-001 | 시크릿·토큰 관리 문서 |
| EXCL-CONTRACT-001 | 고객별 계약서·특약 |
| EXCL-EVAL-001 | 내부 평가표 |
| EXCL-PRICE-OLD-001 | 폐기·효력 종료 문서 (status: retired, 2026-06-30 효력 종료) |
| EXCL-DRAFT-001 | 공개 여부 미확정 문서 (status: draft) |
| EXCL-NOSOURCE-001 | 공식 출처(source_url) 누락 |

## 7절 계산 규칙과 검증

- rules/*.json: 계산기가 실행하는 구조화 규칙과 입력값, 결과, 예외 코드 정의
- tests/*.tests.json: 윤년, 월말, 반올림, 중복 할인, 경곗값을 포함한 테스트 사례 66개
- verify_calculations.py: 테스트 사례의 기대값을 독립적으로 다시 계산해 비교합니다.

    cd 07_공식계산기준
    python verify_calculations.py

## 우선 구축 순서 (명세 13절)

| 우선순위 | 구축 대상 | 이 묶음의 해당 문서 |
|---:|---|---|
| 1 | 상품 목록, 기능 안내, 공식 FAQ | PROD-LIST-001, PROD-FEAT-001, PROD-FAQ-001 |
| 2 | 가격표, 할인 정책, 가격 변경 공지 | PRICE-LIST-001, PRICE-DISC-001, PRICE-CHANGE-001 |
| 3 | 환불·해지·위약금 정책 | 03_환불해지위약금/ |
| 4 | 이용약관, 개인정보 처리방침 | TERMS-SVC-001, PRIVACY-001 |
| 5 | 고객센터 및 업무 접수 안내 | 05_고객지원및업무접수/ |
| 6 | 공식 계산 기준과 입력값 정의서 | 07_공식계산기준/ |
| 7 | 장애·점검 공지 | 06_서비스상태및장애공지/ |
| 8 | 보안 및 개인정보 보호 안내 | 09_보안및개인정보보호/ |
| 9 | 고정 응답과 대화 정책 | 10_고정응답및대화정책/ |
| 10 | 평가·채점 문서 | 08_평가및채점/ |

## 가상 회사 설정 요약

- 회사: 하버소프트웨어. 상품: Harbor Backup(Basic, Pro), Harbor DataHub(Standard, Enterprise), Harbor Desk(2026-09-30 판매 종료, 2027-06-30 서비스 종료)
- 월 이용료(부가세 포함): Backup Basic 19,000원, Pro 49,000원, DataHub Standard 39,000원, Enterprise 129,000원
- 연간 결제 할인 15%(DataHub Enterprise 20%), 교육기관·비영리단체 할인 10%, 신규 가입 프로모션 첫 결제 10%(2026-12-01 ~ 2027-01-31)
- 연간 결제 할인과 프로모션은 중복 불가, 총 할인율 최대 30%
- 환불: 결제일부터 7일 이내이고 유료 기능 미사용이면 전액. 연간 결제 중도 해지는 잔여 이용료에서 위약금을 뺌
- 위약금: 연간 결제 중도 해지 시 남은 계약 기간 월 요금(월 정가 기준)의 10%. 월 결제는 위약금 없음
- 원 미만 절사(금액 계산), 부가세 계산만 원 단위 반올림
