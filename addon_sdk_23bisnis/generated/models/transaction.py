import datetime
from typing import Any, Dict, List, Type, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="Transaction")


@_attrs_define
class Transaction:
    """
    Attributes:
        id (int):
        company_id (int):
        reseller_id (int):
        product_id (int):
        product_name (str):
        status (int):
        message (str):
        jenis (int):
        tujuan (str):
        harga_jual (int):
        harga_beli (int):
        settle_phase (int):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        submitted_via (str):
    """

    id: int
    company_id: int
    reseller_id: int
    product_id: int
    product_name: str
    status: int
    message: str
    jenis: int
    tujuan: str
    harga_jual: int
    harga_beli: int
    settle_phase: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    submitted_via: str
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        company_id = self.company_id

        reseller_id = self.reseller_id

        product_id = self.product_id

        product_name = self.product_name

        status = self.status

        message = self.message

        jenis = self.jenis

        tujuan = self.tujuan

        harga_jual = self.harga_jual

        harga_beli = self.harga_beli

        settle_phase = self.settle_phase

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        submitted_via = self.submitted_via

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_id": company_id,
                "reseller_id": reseller_id,
                "product_id": product_id,
                "product_name": product_name,
                "status": status,
                "message": message,
                "jenis": jenis,
                "tujuan": tujuan,
                "harga_jual": harga_jual,
                "harga_beli": harga_beli,
                "settle_phase": settle_phase,
                "created_at": created_at,
                "updated_at": updated_at,
                "submitted_via": submitted_via,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        id = d.pop("id")

        company_id = d.pop("company_id")

        reseller_id = d.pop("reseller_id")

        product_id = d.pop("product_id")

        product_name = d.pop("product_name")

        status = d.pop("status")

        message = d.pop("message")

        jenis = d.pop("jenis")

        tujuan = d.pop("tujuan")

        harga_jual = d.pop("harga_jual")

        harga_beli = d.pop("harga_beli")

        settle_phase = d.pop("settle_phase")

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        submitted_via = d.pop("submitted_via")

        transaction = cls(
            id=id,
            company_id=company_id,
            reseller_id=reseller_id,
            product_id=product_id,
            product_name=product_name,
            status=status,
            message=message,
            jenis=jenis,
            tujuan=tujuan,
            harga_jual=harga_jual,
            harga_beli=harga_beli,
            settle_phase=settle_phase,
            created_at=created_at,
            updated_at=updated_at,
            submitted_via=submitted_via,
        )

        transaction.additional_properties = d
        return transaction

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
