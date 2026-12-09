from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.redaction_stage import RedactionStage
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.redaction_detectors import RedactionDetectors


T = TypeVar("T", bound="Redaction")


@_attrs_define
class Redaction:
    """
    Attributes:
        detectors (RedactionDetectors): How many values each detector masked
        stage (RedactionStage): write: masked before storage; read: masked for this reader; both
    """

    detectors: RedactionDetectors
    stage: RedactionStage

    def to_dict(self) -> dict[str, Any]:
        from ..models.redaction_detectors import RedactionDetectors

        detectors = self.detectors.to_dict()

        stage = self.stage.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "detectors": detectors,
                "stage": stage,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.redaction_detectors import RedactionDetectors

        d = dict(src_dict)
        detectors = RedactionDetectors.from_dict(d.pop("detectors"))

        stage = RedactionStage(d.pop("stage"))

        redaction = cls(
            detectors=detectors,
            stage=stage,
        )

        return redaction
