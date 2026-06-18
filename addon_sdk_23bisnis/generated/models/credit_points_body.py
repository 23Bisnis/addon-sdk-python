from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreditPointsBody")


@_attrs_define
class CreditPointsBody:
    """
    Attributes:
        reseller_id (int):
        amount (int):
        reason (str):
        idempotency_key (Union[Unset, str]): Fallback if Idempotency-Key header absent.
    """

    reseller_id: int
    amount: int
    reason: str
    idempotency_key: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        reseller_id = self.reseller_id

        amount = self.amount

        reason = self.reason

        idempotency_key = self.idempotency_key

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reseller_id": reseller_id,
                "amount": amount,
                "reason": reason,
            }
        )
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        reseller_id = d.pop("reseller_id")

        amount = d.pop("amount")

        reason = d.pop("reason")

        idempotency_key = d.pop("idempotency_key", UNSET)

        credit_points_body = cls(
            reseller_id=reseller_id,
            amount=amount,
            reason=reason,
            idempotency_key=idempotency_key,
        )

        credit_points_body.additional_properties = d
        return credit_points_body

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
