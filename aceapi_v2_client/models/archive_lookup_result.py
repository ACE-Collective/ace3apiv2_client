from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.archived_email_copy import ArchivedEmailCopy


T = TypeVar("T", bound="ArchiveLookupResult")


@_attrs_define
class ArchiveLookupResult:
    """One requested Message-ID, at its position in the request.

    No copies and no expired_copies: ACE never archived an email with this Message-ID, or archived
    it too long ago for its row to be kept. No copies and some expired_copies: ACE archived it,
    and the email has since expired from the archive.

        Attributes:
            index (int):
            message_id (str): the Message-ID as the archive stores it, in angle brackets
            copies (list[ArchivedEmailCopy]): every archived email with this Message-ID, newest first
            expired_copies (int): emails archived under this Message-ID that have expired
    """

    index: int
    message_id: str
    copies: list[ArchivedEmailCopy]
    expired_copies: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        message_id = self.message_id

        copies = []
        for copies_item_data in self.copies:
            copies_item = copies_item_data.to_dict()
            copies.append(copies_item)

        expired_copies = self.expired_copies

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
                "message_id": message_id,
                "copies": copies,
                "expired_copies": expired_copies,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.archived_email_copy import ArchivedEmailCopy

        d = dict(src_dict)
        index = d.pop("index")

        message_id = d.pop("message_id")

        copies = []
        _copies = d.pop("copies")
        for copies_item_data in _copies:
            copies_item = ArchivedEmailCopy.from_dict(copies_item_data)

            copies.append(copies_item)

        expired_copies = d.pop("expired_copies")

        archive_lookup_result = cls(
            index=index,
            message_id=message_id,
            copies=copies,
            expired_copies=expired_copies,
        )

        archive_lookup_result.additional_properties = d
        return archive_lookup_result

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
