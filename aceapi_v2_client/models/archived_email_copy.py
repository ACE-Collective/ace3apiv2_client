from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="ArchivedEmailCopy")


@_attrs_define
class ArchivedEmailCopy:
    """
    Attributes:
        sha256 (str): the email's sha256: GET /email/archive/{sha256} returns it
        archived_at (datetime.datetime): the last time the email was archived under this Message-ID (UTC)
        size (int): the email's size in bytes
    """

    sha256: str
    archived_at: datetime.datetime
    size: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sha256 = self.sha256

        archived_at = self.archived_at.isoformat()

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sha256": sha256,
                "archived_at": archived_at,
                "size": size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sha256 = d.pop("sha256")

        archived_at = datetime.datetime.fromisoformat(d.pop("archived_at"))

        size = d.pop("size")

        archived_email_copy = cls(
            sha256=sha256,
            archived_at=archived_at,
            size=size,
        )

        archived_email_copy.additional_properties = d
        return archived_email_copy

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
