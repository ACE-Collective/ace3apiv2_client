from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="CommonalityGroup")


@_attrs_define
class CommonalityGroup:
    """
    Attributes:
        alert_uuids (list[str]): the group's alerts, the most strongly linked first
        intensity (float): 0 to 1: how much the group's alerts have in common, from its size and how many observables
            its pairs of alerts share
        shared (int): how many observable values every alert of the group has
        total (int): the most observable values any alert of the group has
        near_identical (bool): every pair of the group's alerts shares at least 90% of the values of the one with more
    """

    alert_uuids: list[str]
    intensity: float
    shared: int
    total: int
    near_identical: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alert_uuids = self.alert_uuids

        intensity = self.intensity

        shared = self.shared

        total = self.total

        near_identical = self.near_identical

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alert_uuids": alert_uuids,
                "intensity": intensity,
                "shared": shared,
                "total": total,
                "near_identical": near_identical,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        alert_uuids = cast(list[str], d.pop("alert_uuids"))

        intensity = d.pop("intensity")

        shared = d.pop("shared")

        total = d.pop("total")

        near_identical = d.pop("near_identical")

        commonality_group = cls(
            alert_uuids=alert_uuids,
            intensity=intensity,
            shared=shared,
            total=total,
            near_identical=near_identical,
        )

        commonality_group.additional_properties = d
        return commonality_group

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
