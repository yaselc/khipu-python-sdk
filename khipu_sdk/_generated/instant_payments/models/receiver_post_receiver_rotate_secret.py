from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.receiver_post_receiver_rotate_secret_grace_period_hours import (
    ReceiverPostReceiverRotateSecretGracePeriodHours,
)

T = TypeVar("T", bound="ReceiverPostReceiverRotateSecret")


@_attrs_define
class ReceiverPostReceiverRotateSecret:
    """Objeto para rotar el secreto de una cuenta de cobro hija.

    Attributes:
        grace_period_hours (ReceiverPostReceiverRotateSecretGracePeriodHours): Horas que el secreto anterior sigue
            funcionando después de la rotación. Con 0 el secreto anterior deja de funcionar de inmediato. Example: 6.
    """

    grace_period_hours: ReceiverPostReceiverRotateSecretGracePeriodHours
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grace_period_hours = self.grace_period_hours.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "grace_period_hours": grace_period_hours,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        grace_period_hours = ReceiverPostReceiverRotateSecretGracePeriodHours(
            d.pop("grace_period_hours")
        )

        receiver_post_receiver_rotate_secret = cls(
            grace_period_hours=grace_period_hours,
        )

        receiver_post_receiver_rotate_secret.additional_properties = d
        return receiver_post_receiver_rotate_secret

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
