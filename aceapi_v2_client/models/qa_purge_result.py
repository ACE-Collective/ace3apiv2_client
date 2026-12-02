from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="QAPurgeResult")


@_attrs_define
class QAPurgeResult:
    """
    Attributes:
        deleted (int): stored files removed; their bytes go at the next CAS GC once nothing else holds them
        remaining (int): files that matched but were held by another transaction (a recorder renewing them); purging
            again removes them
        release_failures (int): holds that could not be released now; they expire on their own
    """

    deleted: int
    remaining: int
    release_failures: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deleted = self.deleted

        remaining = self.remaining

        release_failures = self.release_failures

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deleted": deleted,
                "remaining": remaining,
                "release_failures": release_failures,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        deleted = d.pop("deleted")

        remaining = d.pop("remaining")

        release_failures = d.pop("release_failures")

        qa_purge_result = cls(
            deleted=deleted,
            remaining=remaining,
            release_failures=release_failures,
        )

        qa_purge_result.additional_properties = d
        return qa_purge_result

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
