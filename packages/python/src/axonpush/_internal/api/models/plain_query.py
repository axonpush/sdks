from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.plain_query_sort import PlainQuerySort
from ..models.plain_query_source import PlainQuerySource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.plain_term import PlainTerm


T = TypeVar("T", bound="PlainQuery")


@_attrs_define
class PlainQuery:
    """
    Attributes:
        q (str): Filter bar expression: key:value tokens plus free text
        source (PlainQuerySource): rules alone, or model when the organisation's model mapped words the rules could not
        terms (list[PlainTerm] | None):
        schema (str | Unset): A URL to the JSON Schema for this object.
        range_ (str | Unset): Time preset id (5m, 15m, 30m, 1h, 6h, 24h, 7d, 30d)
        since (str | Unset): Explicit window start (RFC3339) when no preset fits
        sort (PlainQuerySort | Unset):
        unparsed (str | Unset): Words that did not map onto a filter
        until (str | Unset):
    """

    q: str
    source: PlainQuerySource
    terms: list[PlainTerm] | None
    schema: str | Unset = UNSET
    range_: str | Unset = UNSET
    since: str | Unset = UNSET
    sort: PlainQuerySort | Unset = UNSET
    unparsed: str | Unset = UNSET
    until: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.plain_term import PlainTerm

        q = self.q

        source = self.source.value

        terms: list[dict[str, Any]] | None
        if isinstance(self.terms, list):
            terms = []
            for terms_type_0_item_data in self.terms:
                terms_type_0_item = terms_type_0_item_data.to_dict()
                terms.append(terms_type_0_item)

        else:
            terms = self.terms

        schema = self.schema

        range_ = self.range_

        since = self.since

        sort: str | Unset = UNSET
        if not isinstance(self.sort, Unset):
            sort = self.sort.value

        unparsed = self.unparsed

        until = self.until

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "q": q,
                "source": source,
                "terms": terms,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema
        if range_ is not UNSET:
            field_dict["range"] = range_
        if since is not UNSET:
            field_dict["since"] = since
        if sort is not UNSET:
            field_dict["sort"] = sort
        if unparsed is not UNSET:
            field_dict["unparsed"] = unparsed
        if until is not UNSET:
            field_dict["until"] = until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plain_term import PlainTerm

        d = dict(src_dict)
        q = d.pop("q")

        source = PlainQuerySource(d.pop("source"))

        def _parse_terms(data: object) -> list[PlainTerm] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                terms_type_0 = []
                _terms_type_0 = data
                for terms_type_0_item_data in _terms_type_0:
                    terms_type_0_item = PlainTerm.from_dict(terms_type_0_item_data)

                    terms_type_0.append(terms_type_0_item)

                return terms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PlainTerm] | None, data)

        terms = _parse_terms(d.pop("terms"))

        schema = d.pop("$schema", UNSET)

        range_ = d.pop("range", UNSET)

        since = d.pop("since", UNSET)

        _sort = d.pop("sort", UNSET)
        sort: PlainQuerySort | Unset
        if isinstance(_sort, Unset):
            sort = UNSET
        else:
            sort = PlainQuerySort(_sort)

        unparsed = d.pop("unparsed", UNSET)

        until = d.pop("until", UNSET)

        plain_query = cls(
            q=q,
            source=source,
            terms=terms,
            schema=schema,
            range_=range_,
            since=since,
            sort=sort,
            unparsed=unparsed,
            until=until,
        )

        return plain_query
