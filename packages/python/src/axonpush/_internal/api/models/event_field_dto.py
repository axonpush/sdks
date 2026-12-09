from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EventFieldDTO")


@_attrs_define
class EventFieldDTO:
    """
    Attributes:
        name (str):
        samples (list[Any] | None):
        type_ (str):
    """

    name: str
    samples: list[Any] | None
    type_: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        samples: list[Any] | None
        if isinstance(self.samples, list):
            samples = self.samples

        else:
            samples = self.samples

        type_ = self.type_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "samples": samples,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_samples(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                samples_type_0 = cast(list[Any], data)

                return samples_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        samples = _parse_samples(d.pop("samples"))

        type_ = d.pop("type")

        event_field_dto = cls(
            name=name,
            samples=samples,
            type_=type_,
        )

        return event_field_dto
