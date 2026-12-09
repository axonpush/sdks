from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, BinaryIO, Generator, TextIO, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dataset_format_info import DatasetFormatInfo
    from ..models.dataset_licence_info import DatasetLicenceInfo
    from ..models.deid_category_info import DeidCategoryInfo
    from ..models.lawful_basis_info import LawfulBasisInfo


T = TypeVar("T", bound="DatasetExportOptions")


@_attrs_define
class DatasetExportOptions:
    """
    Attributes:
        deid_categories (list[DeidCategoryInfo] | None):
        formats (list[DatasetFormatInfo] | None):
        lawful_bases (list[LawfulBasisInfo] | None):
        licences (list[DatasetLicenceInfo] | None):
        model_providers (int): Configured model credentials for the optional model pass
        sealing (bool): Destination credentials can be stored
        storage (bool): Object storage is configured, so runs can be written
        schema (str | Unset): A URL to the JSON Schema for this object.
    """

    deid_categories: list[DeidCategoryInfo] | None
    formats: list[DatasetFormatInfo] | None
    lawful_bases: list[LawfulBasisInfo] | None
    licences: list[DatasetLicenceInfo] | None
    model_providers: int
    sealing: bool
    storage: bool
    schema: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.dataset_format_info import DatasetFormatInfo
        from ..models.dataset_licence_info import DatasetLicenceInfo
        from ..models.deid_category_info import DeidCategoryInfo
        from ..models.lawful_basis_info import LawfulBasisInfo

        deid_categories: list[dict[str, Any]] | None
        if isinstance(self.deid_categories, list):
            deid_categories = []
            for deid_categories_type_0_item_data in self.deid_categories:
                deid_categories_type_0_item = deid_categories_type_0_item_data.to_dict()
                deid_categories.append(deid_categories_type_0_item)

        else:
            deid_categories = self.deid_categories

        formats: list[dict[str, Any]] | None
        if isinstance(self.formats, list):
            formats = []
            for formats_type_0_item_data in self.formats:
                formats_type_0_item = formats_type_0_item_data.to_dict()
                formats.append(formats_type_0_item)

        else:
            formats = self.formats

        lawful_bases: list[dict[str, Any]] | None
        if isinstance(self.lawful_bases, list):
            lawful_bases = []
            for lawful_bases_type_0_item_data in self.lawful_bases:
                lawful_bases_type_0_item = lawful_bases_type_0_item_data.to_dict()
                lawful_bases.append(lawful_bases_type_0_item)

        else:
            lawful_bases = self.lawful_bases

        licences: list[dict[str, Any]] | None
        if isinstance(self.licences, list):
            licences = []
            for licences_type_0_item_data in self.licences:
                licences_type_0_item = licences_type_0_item_data.to_dict()
                licences.append(licences_type_0_item)

        else:
            licences = self.licences

        model_providers = self.model_providers

        sealing = self.sealing

        storage = self.storage

        schema = self.schema

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deidCategories": deid_categories,
                "formats": formats,
                "lawfulBases": lawful_bases,
                "licences": licences,
                "modelProviders": model_providers,
                "sealing": sealing,
                "storage": storage,
            }
        )
        if schema is not UNSET:
            field_dict["$schema"] = schema

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dataset_format_info import DatasetFormatInfo
        from ..models.dataset_licence_info import DatasetLicenceInfo
        from ..models.deid_category_info import DeidCategoryInfo
        from ..models.lawful_basis_info import LawfulBasisInfo

        d = dict(src_dict)

        def _parse_deid_categories(data: object) -> list[DeidCategoryInfo] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                deid_categories_type_0 = []
                _deid_categories_type_0 = data
                for deid_categories_type_0_item_data in _deid_categories_type_0:
                    deid_categories_type_0_item = DeidCategoryInfo.from_dict(
                        deid_categories_type_0_item_data
                    )

                    deid_categories_type_0.append(deid_categories_type_0_item)

                return deid_categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeidCategoryInfo] | None, data)

        deid_categories = _parse_deid_categories(d.pop("deidCategories"))

        def _parse_formats(data: object) -> list[DatasetFormatInfo] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                formats_type_0 = []
                _formats_type_0 = data
                for formats_type_0_item_data in _formats_type_0:
                    formats_type_0_item = DatasetFormatInfo.from_dict(
                        formats_type_0_item_data
                    )

                    formats_type_0.append(formats_type_0_item)

                return formats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetFormatInfo] | None, data)

        formats = _parse_formats(d.pop("formats"))

        def _parse_lawful_bases(data: object) -> list[LawfulBasisInfo] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lawful_bases_type_0 = []
                _lawful_bases_type_0 = data
                for lawful_bases_type_0_item_data in _lawful_bases_type_0:
                    lawful_bases_type_0_item = LawfulBasisInfo.from_dict(
                        lawful_bases_type_0_item_data
                    )

                    lawful_bases_type_0.append(lawful_bases_type_0_item)

                return lawful_bases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LawfulBasisInfo] | None, data)

        lawful_bases = _parse_lawful_bases(d.pop("lawfulBases"))

        def _parse_licences(data: object) -> list[DatasetLicenceInfo] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                licences_type_0 = []
                _licences_type_0 = data
                for licences_type_0_item_data in _licences_type_0:
                    licences_type_0_item = DatasetLicenceInfo.from_dict(
                        licences_type_0_item_data
                    )

                    licences_type_0.append(licences_type_0_item)

                return licences_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DatasetLicenceInfo] | None, data)

        licences = _parse_licences(d.pop("licences"))

        model_providers = d.pop("modelProviders")

        sealing = d.pop("sealing")

        storage = d.pop("storage")

        schema = d.pop("$schema", UNSET)

        dataset_export_options = cls(
            deid_categories=deid_categories,
            formats=formats,
            lawful_bases=lawful_bases,
            licences=licences,
            model_providers=model_providers,
            sealing=sealing,
            storage=storage,
            schema=schema,
        )

        return dataset_export_options
