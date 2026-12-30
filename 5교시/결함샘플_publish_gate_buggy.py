"""5교시 PR 코드 리뷰 훈련용 Harbor Publish Gate."""

from collections.abc import Iterable
import unicodedata


class PublicationBlockedError(PermissionError):
    """Raised when authorization or content checks reject publication."""


def _validate_inputs(doc_text: str, internal_keywords: Iterable[str]) -> tuple[str, ...]:
    if not isinstance(doc_text, str):
        raise TypeError("doc_text must be a string")
    if isinstance(internal_keywords, (str, bytes)):
        raise TypeError("internal_keywords must be an iterable of strings")

    try:
        keywords = tuple(internal_keywords)
    except TypeError as exc:
        raise TypeError("internal_keywords must be an iterable of strings") from exc

    if any(not isinstance(keyword, str) for keyword in keywords):
        raise TypeError("every internal keyword must be a string")
    if any(not _normalize(keyword) for keyword in keywords):
        raise ValueError("internal keywords must not be empty or whitespace-only")
    return keywords


def _normalize(value: str) -> str:
    """Normalize Unicode compatibility forms, case, and whitespace only."""
    return "".join(unicodedata.normalize("NFKC", value).casefold().split())


def check_public_leak_buggy(doc_text: str, internal_keywords: Iterable[str]) -> list[str]:
    keywords = _validate_inputs(doc_text, internal_keywords)
    normalized_keywords = [(_normalize(keyword), keyword) for keyword in keywords]
    leaked: list[str] = []
    seen: set[str] = set()

    for line in doc_text.splitlines():
        normalized_line = _normalize(line)
        for normalized_keyword, keyword in normalized_keywords:
            if normalized_keyword in normalized_line and keyword not in seen:
                leaked.append(keyword)
                seen.add(keyword)
    return leaked


def assert_publication_allowed(
    doc_text: str,
    internal_keywords: Iterable[str],
    *,
    document_classification: str,
    audience: str,
    user_permissions: Iterable[str],
) -> None:
    """Fail closed unless the user is authorized and the text has no leaks.

    A permission entry must exactly match the document classification. PUBLIC_CS
    audiences cannot receive INTERNAL_OPS-classified documents.
    """
    if not isinstance(document_classification, str) or not document_classification.strip():
        raise ValueError("document_classification must be a non-empty string")
    if not isinstance(audience, str) or not audience.strip():
        raise ValueError("audience must be a non-empty string")
    if isinstance(user_permissions, (str, bytes)):
        raise TypeError("user_permissions must be an iterable of strings")
    try:
        permissions = tuple(user_permissions)
    except TypeError as exc:
        raise TypeError("user_permissions must be an iterable of strings") from exc
    if any(not isinstance(permission, str) for permission in permissions):
        raise TypeError("every user permission must be a string")

    classification = document_classification.strip().upper()
    audiences = {item.strip().upper() for item in audience.split(",")}
    normalized_permissions = {permission.strip().upper() for permission in permissions}
    if classification == "INTERNAL_OPS" and "PUBLIC_CS" in audiences:
        raise PublicationBlockedError("INTERNAL_OPS documents cannot be published to PUBLIC_CS")
    if classification not in normalized_permissions:
        raise PublicationBlockedError("user lacks permission for this document classification")

    if check_public_leak_buggy(doc_text, internal_keywords):
        raise PublicationBlockedError("internal content was detected; publication is blocked")
