from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExcludedTest")


@_attrs_define
class ExcludedTest:
    """
    Attributes:
        guid (str):
        name (str):
        technique (str):
        excluded_at (datetime.datetime):
        exclusion_reason (str):
        excluded_by (None | str | Unset): who excluded it (username)
    """

    guid: str
    name: str
    technique: str
    excluded_at: datetime.datetime
    exclusion_reason: str
    excluded_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        guid = self.guid

        name = self.name

        technique = self.technique

        excluded_at = self.excluded_at.isoformat()

        exclusion_reason = self.exclusion_reason

        excluded_by: None | str | Unset
        if isinstance(self.excluded_by, Unset):
            excluded_by = UNSET
        else:
            excluded_by = self.excluded_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "guid": guid,
                "name": name,
                "technique": technique,
                "excluded_at": excluded_at,
                "exclusion_reason": exclusion_reason,
            }
        )
        if excluded_by is not UNSET:
            field_dict["excluded_by"] = excluded_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        guid = d.pop("guid")

        name = d.pop("name")

        technique = d.pop("technique")

        excluded_at = datetime.datetime.fromisoformat(d.pop("excluded_at"))

        exclusion_reason = d.pop("exclusion_reason")

        def _parse_excluded_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        excluded_by = _parse_excluded_by(d.pop("excluded_by", UNSET))

        excluded_test = cls(
            guid=guid,
            name=name,
            technique=technique,
            excluded_at=excluded_at,
            exclusion_reason=exclusion_reason,
            excluded_by=excluded_by,
        )

        excluded_test.additional_properties = d
        return excluded_test

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
