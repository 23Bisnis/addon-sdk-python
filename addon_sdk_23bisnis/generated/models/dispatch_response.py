from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dispatch_response_outcome import DispatchResponseOutcome
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dispatch_response_raw import DispatchResponseRaw


T = TypeVar("T", bound="DispatchResponse")


@_attrs_define
class DispatchResponse:
    """
    Attributes:
        outcome (DispatchResponseOutcome):
        supplier_ref (Union[Unset, str]):
        message (Union[Unset, str]):
        raw (Union[Unset, DispatchResponseRaw]):
    """

    outcome: DispatchResponseOutcome
    supplier_ref: Union[Unset, str] = UNSET
    message: Union[Unset, str] = UNSET
    raw: Union[Unset, "DispatchResponseRaw"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        outcome = self.outcome.value

        supplier_ref = self.supplier_ref

        message = self.message

        raw: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.raw, Unset):
            raw = self.raw.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outcome": outcome,
            }
        )
        if supplier_ref is not UNSET:
            field_dict["supplier_ref"] = supplier_ref
        if message is not UNSET:
            field_dict["message"] = message
        if raw is not UNSET:
            field_dict["raw"] = raw

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.dispatch_response_raw import DispatchResponseRaw

        d = src_dict.copy()
        outcome = DispatchResponseOutcome(d.pop("outcome"))

        supplier_ref = d.pop("supplier_ref", UNSET)

        message = d.pop("message", UNSET)

        _raw = d.pop("raw", UNSET)
        raw: Union[Unset, DispatchResponseRaw]
        if isinstance(_raw, Unset):
            raw = UNSET
        else:
            raw = DispatchResponseRaw.from_dict(_raw)

        dispatch_response = cls(
            outcome=outcome,
            supplier_ref=supplier_ref,
            message=message,
            raw=raw,
        )

        dispatch_response.additional_properties = d
        return dispatch_response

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
