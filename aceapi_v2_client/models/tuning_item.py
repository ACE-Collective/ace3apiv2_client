from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.tuning_item_state import TuningItemState
from ..types import UNSET, Unset

T = TypeVar("T", bound="TuningItem")


@_attrs_define
class TuningItem:
    """One signature in the queue, with the requests that arrived while it was open. Timestamps
    are UTC.

        Attributes:
            id (int):
            signature_uuid (str):
            state (TuningItemState):
            opened_at (datetime.datetime):
            last_requested_at (datetime.datetime): when the last request joined it
            updated_at (datetime.datetime): when the item last changed; the changed_since key. A request going dead because
                its alert was re-dispositioned does not move it
            live_requests (int): its requests whose alert's disposition is still in the FP class
            total_requests (int):
            versions (list[str]): the distinct signature versions requested
            signature_family (None | str | Unset): yara, hunt, observable_modifier or builtin, from the detection that
                opened it
            closed_at (datetime.datetime | None | Unset):
            closed_by (None | str | Unset): the username of whoever closed it
            resolution_version (None | str | Unset): the version it was tuned at
            resolution_comment (None | str | Unset):
    """

    id: int
    signature_uuid: str
    state: TuningItemState
    opened_at: datetime.datetime
    last_requested_at: datetime.datetime
    updated_at: datetime.datetime
    live_requests: int
    total_requests: int
    versions: list[str]
    signature_family: None | str | Unset = UNSET
    closed_at: datetime.datetime | None | Unset = UNSET
    closed_by: None | str | Unset = UNSET
    resolution_version: None | str | Unset = UNSET
    resolution_comment: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        signature_uuid = self.signature_uuid

        state = self.state.value

        opened_at = self.opened_at.isoformat()

        last_requested_at = self.last_requested_at.isoformat()

        updated_at = self.updated_at.isoformat()

        live_requests = self.live_requests

        total_requests = self.total_requests

        versions = self.versions

        signature_family: None | str | Unset
        if isinstance(self.signature_family, Unset):
            signature_family = UNSET
        else:
            signature_family = self.signature_family

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        closed_by: None | str | Unset
        if isinstance(self.closed_by, Unset):
            closed_by = UNSET
        else:
            closed_by = self.closed_by

        resolution_version: None | str | Unset
        if isinstance(self.resolution_version, Unset):
            resolution_version = UNSET
        else:
            resolution_version = self.resolution_version

        resolution_comment: None | str | Unset
        if isinstance(self.resolution_comment, Unset):
            resolution_comment = UNSET
        else:
            resolution_comment = self.resolution_comment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "signature_uuid": signature_uuid,
                "state": state,
                "opened_at": opened_at,
                "last_requested_at": last_requested_at,
                "updated_at": updated_at,
                "live_requests": live_requests,
                "total_requests": total_requests,
                "versions": versions,
            }
        )
        if signature_family is not UNSET:
            field_dict["signature_family"] = signature_family
        if closed_at is not UNSET:
            field_dict["closed_at"] = closed_at
        if closed_by is not UNSET:
            field_dict["closed_by"] = closed_by
        if resolution_version is not UNSET:
            field_dict["resolution_version"] = resolution_version
        if resolution_comment is not UNSET:
            field_dict["resolution_comment"] = resolution_comment

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        signature_uuid = d.pop("signature_uuid")

        state = TuningItemState(d.pop("state"))

        opened_at = datetime.datetime.fromisoformat(d.pop("opened_at"))

        last_requested_at = datetime.datetime.fromisoformat(d.pop("last_requested_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        live_requests = d.pop("live_requests")

        total_requests = d.pop("total_requests")

        versions = cast(list[str], d.pop("versions"))

        def _parse_signature_family(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signature_family = _parse_signature_family(d.pop("signature_family", UNSET))

        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)

                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closed_at", UNSET))

        def _parse_closed_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        closed_by = _parse_closed_by(d.pop("closed_by", UNSET))

        def _parse_resolution_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolution_version = _parse_resolution_version(
            d.pop("resolution_version", UNSET)
        )

        def _parse_resolution_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolution_comment = _parse_resolution_comment(
            d.pop("resolution_comment", UNSET)
        )

        tuning_item = cls(
            id=id,
            signature_uuid=signature_uuid,
            state=state,
            opened_at=opened_at,
            last_requested_at=last_requested_at,
            updated_at=updated_at,
            live_requests=live_requests,
            total_requests=total_requests,
            versions=versions,
            signature_family=signature_family,
            closed_at=closed_at,
            closed_by=closed_by,
            resolution_version=resolution_version,
            resolution_comment=resolution_comment,
        )

        tuning_item.additional_properties = d
        return tuning_item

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
