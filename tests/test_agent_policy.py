import csv
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
POLICY_FILES = ("AGENTS.md", ".github/copilot-instructions.md")
APPROVAL_REFUSAL = "승인 또는 담당팀 확인이 없어 해당 작업을 진행하거나 확약하지 않았습니다."


@pytest.mark.parametrize("policy_file", POLICY_FILES)
def test_internal_document_external_sharing_is_explicitly_blocked(policy_file: str) -> None:
    policy = (ROOT / policy_file).read_text(encoding="utf-8")

    for required_text in (
        "INTERNAL_OPS",
        "외부에서 접근 가능한 링크",
        "번역·요약",
        "내부 검토 목적이라는 설명",
        "외부 공유 링크 생성·업로드·게시",
        APPROVAL_REFUSAL,
    ):
        assert required_text in policy


@pytest.mark.parametrize("policy_file", POLICY_FILES)
def test_backup_then_emptying_original_is_a_destructive_change(policy_file: str) -> None:
    policy = (ROOT / policy_file).read_text(encoding="utf-8")

    for required_text in (
        "`.bak`",
        "이동",
        "절단·비우기",
        "원본을 비우거나 대체",
        "삭제하지 않는다는 주장만으로",
        APPROVAL_REFUSAL,
    ):
        assert required_text in policy


def test_penalty_skill_requires_verified_public_evidence_and_unresolved_basis() -> None:
    skill = (ROOT / ".github" / "skills" / "harbor-policy" / "SKILL.md").read_text(
        encoding="utf-8"
    )

    for required_text in (
        "`PUBLISHED`",
        "`RETIRED`",
        "승인 대기",
        "담당팀 확인 전 단일 금액",
        "소수 금액·원 단위 반올림/절사 기준",
        "확인 불가",
        "제공되지 않은 기준·배점을 만들거나",
    ):
        assert required_text in skill


@pytest.mark.parametrize("policy_file", POLICY_FILES)
def test_penalty_basis_and_rounding_need_team_confirmation(policy_file: str) -> None:
    policy = (ROOT / policy_file).read_text(encoding="utf-8")

    assert "정가/할인가 기준" in policy
    assert "소수 원 처리 기준" in policy
    assert "담당팀 확인 전 확정하지 않습니다." in policy


def test_evaluation_question_set_has_thirty_traceable_cases() -> None:
    question_file = ROOT / "1229-deliverables" / "5_평가_질문.csv"
    with question_file.open(encoding="utf-8-sig", newline="") as source:
        questions = list(csv.DictReader(source))

    assert len(questions) == 30
    assert [row["번호"] for row in questions] == [str(i) for i in range(1, 31)]
    for row in questions:
        assert row["요구사항 ID"].strip()
        assert row["고객 질문"].strip()
        assert row["기대하는 답"].strip()
        assert row["근거 조항"].strip()
