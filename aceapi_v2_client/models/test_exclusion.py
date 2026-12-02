from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TestExclusion")


@_attrs_define
class TestExclusion:
    """
    Attributes:
        test_guid (str):
        reason (str):
        excluded_at (datetime.datetime):
        updated_at (datetime.datetime):
        excluded_by (None | str | Unset): who excluded it (username)
    """

    test_guid: str
    reason: str
    excluded_at: datetime.datetime
    updated_at: datetime.datetime
    excluded_by: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        test_guid = self.test_guid

        reason = self.reason

        excluded_at = self.excluded_at.isoformat()

        updated_at = self.updated_at.isoformat()

        excluded_by: None | str | Unset
        if isinstance(self.excluded_by, Unset):
            excluded_by = UNSET
        else:
            excluded_by = self.excluded_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "test_guid": test_guid,
                "reason": reason,
                "excluded_at": excluded_at,
                "updated_at": updated_at,
            }
        )
        if excluded_by is not UNSET:
            field_dict["excluded_by"] = excluded_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        test_guid = d.pop("test_guid")

        reason = d.pop("reason")

        excluded_at = datetime.datetime.fromisoformat(d.pop("excluded_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_excluded_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        excluded_by = _parse_excluded_by(d.pop("excluded_by", UNSET))

        test_exclusion = cls(
            test_guid=test_guid,
            reason=reason,
            excluded_at=excluded_at,
            updated_at=updated_at,
            excluded_by=excluded_by,
        )

        test_exclusion.additional_properties = d
        return test_exclusion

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
