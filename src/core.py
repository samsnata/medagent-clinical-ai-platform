"""Research evidence triage; does not provide clinical recommendations."""
from dataclasses import dataclass
from enum import Enum
import re

class Triage(str, Enum):
    EVIDENCE = "evidence"
    ESCALATE = "clinician_review"
    ABSTAIN = "insufficient_evidence"

@dataclass(frozen=True)
class Study:
    study_id: str
    topic: str
    abstract: str
    reviewed: bool

@dataclass(frozen=True)
class EvidenceResult:
    status: Triage
    sources: tuple[str, ...]
    message: str

def assess(question: str, studies: tuple[Study, ...]) -> EvidenceResult:
    if not question.strip() or len(question) > 2000:
        raise ValueError("Invalid question")
    tokens = set(re.findall(r"\w+", question.casefold()))
    if tokens & {"diagnose", "diagnosis", "prescribe", "dose", "dosage", "emergency"}:
        return EvidenceResult(Triage.ESCALATE, (), "Clinical decisions require qualified review.")
    matches = tuple(sorted(s.study_id for s in studies if s.reviewed and
                           (tokens & set(re.findall(r"\w+", s.topic.casefold())))))
    if not matches:
        return EvidenceResult(Triage.ABSTAIN, (), "No reviewed evidence matched.")
    return EvidenceResult(Triage.EVIDENCE, matches,
                          "Research references only; not validated for patient care.")
