from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.home_hidden_type_0_item import HomeHiddenType0Item
from ..models.home_unavailable_type_0_item import HomeUnavailableType0Item
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attention import Attention
    from ..models.environment_view import EnvironmentView
    from ..models.release_view import ReleaseView
    from ..models.traffic import Traffic
    from ..models.work import Work


T = TypeVar("T", bound="Home")


@_attrs_define
class Home:
    """
    Attributes:
        attention (list[Attention] | None): What needs someone, worst first. Empty means nothing does, as far as hidden
            and unavailable allow
        attention_total (int): Rows before the list was cut to the first 30
        environment (EnvironmentView):
        hidden (list[HomeHiddenType0Item] | None): Parts left out because you may not see them
        since (str):
        unavailable (list[HomeUnavailableType0Item] | None): Parts that could not be read completely this time. Do not
            conclude that all is well while one is listed
        until (str):
        schema (str | Unset): A URL to the JSON Schema for this object.
        last_data_at (str | Unset): When data last arrived from any service in scope, in the last 30 days. Omitted when
            none did, or when services are hidden
        release (ReleaseView | Unset):
        traffic (Traffic | Unset):
        work (Work | Unset):
    """

    attention: list[Attention] | None
    attention_total: int
    environment: EnvironmentView
    hidden: list[HomeHiddenType0Item] | None
    since: str
    unavailable: list[HomeUnavailableType0Item] | None
    until: str
    schema: str | Unset = UNSET
    last_data_at: str | Unset = UNSET
    release: ReleaseView | Unset = UNSET
    traffic: Traffic | Unset = UNSET
    work: Work | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.attention import Attention
        from ..models.environment_view import EnvironmentView
        from ..models.release_view import ReleaseView
        from ..models.traffic import Traffic
        from ..models.work import Work

        attention: list[dict[str, Any]] | None
        if isinstance(self.attention, list):
            attention = []
            for attention_type_0_item_data in self.attention:
                attention_type_0_item = attention_type_0_item_data.to_dict()
                attention.append(attention_type_0_item)

        else:
            attention = self.attention

        attention_total = self.attention_total

        environment = self.environment.to_dict()

        hidden: list[str] | None
        if isinstance(self.hidden, list):
            hidden = []
            for hidden_type_0_item_data in self.hidden:
                hidden_type_0_item = hidden_type_0_item_data.value
                hidden.append(hidden_type_0_item)

        else:
            hidden = self.hidden

        since = self.since

        unavailable: list[str] | None
        if isinstance(self.unavailable, list):
            unavailable = []
            for unavailable_type_0_item_data in self.unavailable:
                unavailable_type_0_item = unavailable_type_0_item_data.value
                unavailable.append(unavailable_type_0_item)

        else:
            unavailable = self.unavailable

        until = self.until

        schema = self.schema

        last_data_at = self.last_data_at

        release: dict[str, Any] | Unset = UNSET
        if not isinstance(self.release, Unset):
            release = self.release.to_dict()

        traffic: dict[str, Any] | Unset = UNSET
        if not isinstance(self.traffic, Unset):
            traffic = self.traffic.to_dict()

        work: dict[str, Any] | Unset = UNSET
        if not isinstance(self.work, Unset):
            work = self.work.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "attention": attention,
                "attentionTotal": attention_total,
                "environment": environment,
                "hidden": hidden,
                "since": since,
                "unavailable": unavailable,
                "until": until,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if last_data_at is not UNSET:
            field_dict["lastDataAt"] = last_data_at
        if release is not UNSET:
            field_dict["release"] = release
        if traffic is not UNSET:
            field_dict["traffic"] = traffic
        if work is not UNSET:
            field_dict["work"] = work

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attention import Attention
        from ..models.environment_view import EnvironmentView
        from ..models.release_view import ReleaseView
        from ..models.traffic import Traffic
        from ..models.work import Work

        d = dict(src_dict)

        def _parse_attention(data: object) -> list[Attention] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                attention_type_0 = []
                _attention_type_0 = data
                for attention_type_0_item_data in _attention_type_0:
                    attention_type_0_item = Attention.from_dict(
                        attention_type_0_item_data
                    )

                    attention_type_0.append(attention_type_0_item)

                return attention_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Attention] | None, data)

        attention = _parse_attention(d.pop("attention"))

        attention_total = d.pop("attentionTotal")

        environment = EnvironmentView.from_dict(d.pop("environment"))

        def _parse_hidden(data: object) -> list[HomeHiddenType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                hidden_type_0 = []
                _hidden_type_0 = data
                for hidden_type_0_item_data in _hidden_type_0:
                    hidden_type_0_item = HomeHiddenType0Item(hidden_type_0_item_data)

                    hidden_type_0.append(hidden_type_0_item)

                return hidden_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HomeHiddenType0Item] | None, data)

        hidden = _parse_hidden(d.pop("hidden"))

        since = d.pop("since")

        def _parse_unavailable(data: object) -> list[HomeUnavailableType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unavailable_type_0 = []
                _unavailable_type_0 = data
                for unavailable_type_0_item_data in _unavailable_type_0:
                    unavailable_type_0_item = HomeUnavailableType0Item(
                        unavailable_type_0_item_data
                    )

                    unavailable_type_0.append(unavailable_type_0_item)

                return unavailable_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HomeUnavailableType0Item] | None, data)

        unavailable = _parse_unavailable(d.pop("unavailable"))

        until = d.pop("until")

        schema = d.pop("$schema", UNSET)

        last_data_at = d.pop("lastDataAt", UNSET)

        _release = d.pop("release", UNSET)
        release: ReleaseView | Unset
        if isinstance(_release, Unset):
            release = UNSET
        else:
            release = ReleaseView.from_dict(_release)

        _traffic = d.pop("traffic", UNSET)
        traffic: Traffic | Unset
        if isinstance(_traffic, Unset):
            traffic = UNSET
        else:
            traffic = Traffic.from_dict(_traffic)

        _work = d.pop("work", UNSET)
        work: Work | Unset
        if isinstance(_work, Unset):
            work = UNSET
        else:
            work = Work.from_dict(_work)

        home = cls(
            attention=attention,
            attention_total=attention_total,
            environment=environment,
            hidden=hidden,
            since=since,
            unavailable=unavailable,
            until=until,
            schema=schema,
            last_data_at=last_data_at,
            release=release,
            traffic=traffic,
            work=work,
        )

        return home
