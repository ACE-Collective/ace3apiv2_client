from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="TuningRequestRow")


@_attrs_define
class TuningRequestRow:
    """One analyst's request that the item's signature be tuned because of one alert.

    Attributes:
        id (int):
        alert_uuid (str):
        signature_version (str): the version that fired on the alert
        requested_at (datetime.datetime):
        live (bool): the alert's disposition is still in the FP class
        can_withdraw (bool): whether the caller may withdraw this request now
        requested_by (None | str | Unset): the requester's username; null once deleted
        comment (None | str | Unset): the disposition comment, if there was one
    """

    id: int
    alert_uuid: str
    signature_version: str
    requested_at: datetime.datetime
    live: bool
    can_withdraw: bool
    requested_by: None | str | Unset = UNSET
    comment: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        alert_uuid = self.alert_uuid

        signature_version = self.signature_version

        requested_at = self.requested_at.isoformat()

        live = self.live

        can_withdraw = self.can_withdraw

        requested_by: None | str | Unset
        if isinstance(self.requested_by, Unset):
            requested_by = UNSET
        else:
            requested_by = self.requested_by

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "alert_uuid": alert_uuid,
                "signature_version": signature_version,
                "requested_at": requested_at,
                "live": live,
                "can_withdraw": can_withdraw,
            }
        )
        if requested_by is not UNSET:
            field_dict["requested_by"] = requested_by
        if comment is not UNSET:
            field_dict["comment"] = comment

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        alert_uuid = d.pop("alert_uuid")

        signature_version = d.pop("signature_version")

        requested_at = datetime.datetime.fromisoformat(d.pop("requested_at"))

        live = d.pop("live")

        can_withdraw = d.pop("can_withdraw")

        def _parse_requested_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requested_by = _parse_requested_by(d.pop("requested_by", UNSET))

        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))

        tuning_request_row = cls(
            id=id,
            alert_uuid=alert_uuid,
            signature_version=signature_version,
            requested_at=requested_at,
            live=live,
            can_withdraw=can_withdraw,
            requested_by=requested_by,
            comment=comment,
        )

        tuning_request_row.additional_properties = d
        return tuning_request_row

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
