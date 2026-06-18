from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dispatch_request_metadata import DispatchRequestMetadata


T = TypeVar("T", bound="DispatchRequest")


@_attrs_define
class DispatchRequest:
    """
    Attributes:
        ref_id (str):
        tenant_id (str): String-encoded tenant id (see DispatchInput.TenantID in appadapter.go).
        install_id (str): String-encoded install id (see DispatchInput.InstallID in appadapter.go).
        sku (str):
        destination (str):
        amount_idr (int):
        metadata (Union[Unset, DispatchRequestMetadata]):
    """

    ref_id: str
    tenant_id: str
    install_id: str
    sku: str
    destination: str
    amount_idr: int
    metadata: Union[Unset, "DispatchRequestMetadata"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        ref_id = self.ref_id

        tenant_id = self.tenant_id

        install_id = self.install_id

        sku = self.sku

        destination = self.destination

        amount_idr = self.amount_idr

        metadata: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ref_id": ref_id,
                "tenant_id": tenant_id,
                "install_id": install_id,
                "sku": sku,
                "destination": destination,
                "amount_idr": amount_idr,
            }
        )
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.dispatch_request_metadata import DispatchRequestMetadata

        d = src_dict.copy()
        ref_id = d.pop("ref_id")

        tenant_id = d.pop("tenant_id")

        install_id = d.pop("install_id")

        sku = d.pop("sku")

        destination = d.pop("destination")

        amount_idr = d.pop("amount_idr")

        _metadata = d.pop("metadata", UNSET)
        metadata: Union[Unset, DispatchRequestMetadata]
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = DispatchRequestMetadata.from_dict(_metadata)

        dispatch_request = cls(
            ref_id=ref_id,
            tenant_id=tenant_id,
            install_id=install_id,
            sku=sku,
            destination=destination,
            amount_idr=amount_idr,
            metadata=metadata,
        )

        dispatch_request.additional_properties = d
        return dispatch_request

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
