from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.patch_reseller_metadata_body_metadata import PatchResellerMetadataBodyMetadata


T = TypeVar("T", bound="PatchResellerMetadataBody")


@_attrs_define
class PatchResellerMetadataBody:
    """
    Attributes:
        metadata (PatchResellerMetadataBodyMetadata): Arbitrary key-value metadata. Forbidden keys: balance_idr,
            balance, pin, role, is_active, blocked, markup, nomor_hp, email, nama, kind.
    """

    metadata: "PatchResellerMetadataBodyMetadata"
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        metadata = self.metadata.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "metadata": metadata,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.patch_reseller_metadata_body_metadata import PatchResellerMetadataBodyMetadata

        d = src_dict.copy()
        metadata = PatchResellerMetadataBodyMetadata.from_dict(d.pop("metadata"))

        patch_reseller_metadata_body = cls(
            metadata=metadata,
        )

        patch_reseller_metadata_body.additional_properties = d
        return patch_reseller_metadata_body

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
