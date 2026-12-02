from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="CommonalityObservable")


@_attrs_define
class CommonalityObservable:
    """One observable value. The alerts may have it under more than one type (an address as both the sender
    and the return path): `types` lists them, most useful first, and `type` is the first.

        Attributes:
            type_ (str):
            types (list[str]):
            value (str):
            alert_uuids (list[str]): the requested alerts that have it
            group (int): index in `groups` of the first group with an alert that has it
            groups (list[int]): indexes of every group with an alert that has it; more than one means it links groups
    """

    type_: str
    types: list[str]
    value: str
    alert_uuids: list[str]
    group: int
    groups: list[int]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        types = self.types

        value = self.value

        alert_uuids = self.alert_uuids

        group = self.group

        groups = self.groups

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "types": types,
                "value": value,
                "alert_uuids": alert_uuids,
                "group": group,
                "groups": groups,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        types = cast(list[str], d.pop("types"))

        value = d.pop("value")

        alert_uuids = cast(list[str], d.pop("alert_uuids"))

        group = d.pop("group")

        groups = cast(list[int], d.pop("groups"))

        commonality_observable = cls(
            type_=type_,
            types=types,
            value=value,
            alert_uuids=alert_uuids,
            group=group,
            groups=groups,
        )

        commonality_observable.additional_properties = d
        return commonality_observable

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
