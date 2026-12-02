from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="QAPurgeRequest")


@_attrs_define
class QAPurgeRequest:
    """What to purge from one signature: whole versions, or chosen files. Exactly one of the two.

    Attributes:
        versions (list[str] | None | Unset): purge every stored file of these versions
        match_ids (list[int] | None | Unset): purge these stored files; at most yara_qa.max_bulk_download_files, and
            only those of this signature
        reason (None | str | Unset): recorded in the audit log
    """

    versions: list[str] | None | Unset = UNSET
    match_ids: list[int] | None | Unset = UNSET
    reason: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        versions: list[str] | None | Unset
        if isinstance(self.versions, Unset):
            versions = UNSET
        elif isinstance(self.versions, list):
            versions = self.versions

        else:
            versions = self.versions

        match_ids: list[int] | None | Unset
        if isinstance(self.match_ids, Unset):
            match_ids = UNSET
        elif isinstance(self.match_ids, list):
            match_ids = self.match_ids

        else:
            match_ids = self.match_ids

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if versions is not UNSET:
            field_dict["versions"] = versions
        if match_ids is not UNSET:
            field_dict["match_ids"] = match_ids
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_versions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                versions_type_0 = cast(list[str], data)

                return versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        versions = _parse_versions(d.pop("versions", UNSET))

        def _parse_match_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                match_ids_type_0 = cast(list[int], data)

                return match_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        match_ids = _parse_match_ids(d.pop("match_ids", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        qa_purge_request = cls(
            versions=versions,
            match_ids=match_ids,
            reason=reason,
        )

        return qa_purge_request
