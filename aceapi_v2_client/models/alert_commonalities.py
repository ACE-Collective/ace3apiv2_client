from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.alert_commonalities_related import AlertCommonalitiesRelated
    from ..models.alert_commonalities_type_ancestors import (
        AlertCommonalitiesTypeAncestors,
    )
    from ..models.commonality_group import CommonalityGroup
    from ..models.commonality_observable import CommonalityObservable


T = TypeVar("T", bound="AlertCommonalities")


@_attrs_define
class AlertCommonalities:
    """The requested alerts grouped by the observables they share. Alerts sharing two or more observables
    are grouped together; alerts sharing only one are grouped only with alerts no stronger group took.

        Attributes:
            groups (list[CommonalityGroup]):
            observables (list[CommonalityObservable]): every observable value two or more of the alerts have, ordered by
                group and, within a group, most useful first: values that link groups, then by type
                (gui.commonalities_priority_types), then by how many of the group's alerts have it
            related (AlertCommonalitiesRelated): alert uuid -> how many other requested alerts share at least one observable
                with it
            unrelated (int): how many requested alerts share nothing with any other
            type_ancestors (AlertCommonalitiesTypeAncestors | Unset): each type in `observables` -> the types it extends,
                nearest first (email_from -> [email_address]), so a type without a color of its own takes its parent's
    """

    groups: list[CommonalityGroup]
    observables: list[CommonalityObservable]
    related: AlertCommonalitiesRelated
    unrelated: int
    type_ancestors: AlertCommonalitiesTypeAncestors | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

        observables = []
        for observables_item_data in self.observables:
            observables_item = observables_item_data.to_dict()
            observables.append(observables_item)

        related = self.related.to_dict()

        unrelated = self.unrelated

        type_ancestors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.type_ancestors, Unset):
            type_ancestors = self.type_ancestors.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groups": groups,
                "observables": observables,
                "related": related,
                "unrelated": unrelated,
            }
        )
        if type_ancestors is not UNSET:
            field_dict["type_ancestors"] = type_ancestors

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.alert_commonalities_related import AlertCommonalitiesRelated
        from ..models.alert_commonalities_type_ancestors import (
            AlertCommonalitiesTypeAncestors,
        )
        from ..models.commonality_group import CommonalityGroup
        from ..models.commonality_observable import CommonalityObservable

        d = dict(src_dict)
        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = CommonalityGroup.from_dict(groups_item_data)

            groups.append(groups_item)

        observables = []
        _observables = d.pop("observables")
        for observables_item_data in _observables:
            observables_item = CommonalityObservable.from_dict(observables_item_data)

            observables.append(observables_item)

        related = AlertCommonalitiesRelated.from_dict(d.pop("related"))

        unrelated = d.pop("unrelated")

        _type_ancestors = d.pop("type_ancestors", UNSET)
        type_ancestors: AlertCommonalitiesTypeAncestors | Unset
        if isinstance(_type_ancestors, Unset):
            type_ancestors = UNSET
        else:
            type_ancestors = AlertCommonalitiesTypeAncestors.from_dict(_type_ancestors)

        alert_commonalities = cls(
            groups=groups,
            observables=observables,
            related=related,
            unrelated=unrelated,
            type_ancestors=type_ancestors,
        )

        alert_commonalities.additional_properties = d
        return alert_commonalities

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
