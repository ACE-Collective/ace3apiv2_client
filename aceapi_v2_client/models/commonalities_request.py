from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommonalitiesRequest")


@_attrs_define
class CommonalitiesRequest:
    """
    Attributes:
        alert_uuids (list[str]): the alerts to compare, in the order the page lists them
        ignore (list[str] | Unset): observables (`type:value`) to leave out of the grouping
    """

    alert_uuids: list[str]
    ignore: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alert_uuids = self.alert_uuids

        ignore: list[str] | Unset = UNSET
        if not isinstance(self.ignore, Unset):
            ignore = self.ignore

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alert_uuids": alert_uuids,
            }
        )
        if ignore is not UNSET:
            field_dict["ignore"] = ignore

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        alert_uuids = cast(list[str], d.pop("alert_uuids"))

        ignore = cast(list[str], d.pop("ignore", UNSET))

        commonalities_request = cls(
            alert_uuids=alert_uuids,
            ignore=ignore,
        )

        commonalities_request.additional_properties = d
        return commonalities_request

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
