---
name: harbor-skill-authoring
description: 업무 스킬 작성·개선(WHAT)을 요청받을 때(WHEN) 사용한다. 정책 응대·코드 구현(DO NOT USE)에는 사용하지 않는다.
---

# 업무 스킬 작성
- 새 스킬은 `.github/skills/{name}/SKILL.md`에 만들고 `name`을 폴더명과 일치시킨다.
- description에 WHAT(업무), WHEN(호출 상황), DO NOT USE(제외 범위)를 쓴다.
- 1스킬 1업무. 이 파일을 포함한 모든 스킬은 500줄 미만으로 유지한다.
- 기존 스킬과 `AGENTS.md`를 확인해 중복·공통 규칙 복붙을 피한다. 목적·입력·절차·출력·경계와 필요한 HITL을 명시하고 기존 필수 정지 형식을 보존한다.
- 근거나 승인이 불명확하면 추측·실행하지 않는다. 저장 전 이름, 범위, 권한, 줄 수와 글자 수를 점검한다.
