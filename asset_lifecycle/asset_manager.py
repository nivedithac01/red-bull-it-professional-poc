"""
IT Asset Lifecycle Manager
Demonstrates IT asset tracking and lifecycle automation for Red Bull's London IT team.
"""
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import List, Optional
from enum import Enum


class AssetStatus(Enum):
    AVAILABLE = "available"
    ASSIGNED = "assigned"
    IN_REPAIR = "in_repair"
    DECOMMISSIONED = "decommissioned"
    PENDING_RETURN = "pending_return"


@dataclass
class Asset:
    asset_tag: str
    asset_type: str         # laptop / desktop / monitor / peripheral / phone
    make: str
    model: str
    serial_number: str
    purchase_date: datetime
    status: AssetStatus = AssetStatus.AVAILABLE
    assigned_to: Optional[str] = None
    assigned_date: Optional[datetime] = None
    location: str = "London HQ"
    warranty_years: int = 3

    @property
    def age_years(self) -> float:
        return (datetime.now() - self.purchase_date).days / 365.25

    @property
    def warranty_expiry(self) -> datetime:
        return self.purchase_date + timedelta(days=self.warranty_years * 365)

    @property
    def is_warranty_active(self) -> bool:
        return datetime.now() < self.warranty_expiry

    @property
    def is_due_for_refresh(self) -> bool:
        return self.age_years >= 3.5


class AssetManager:
    """
    Manages IT asset lifecycle from procurement to decommission.
    """

    def __init__(self):
        self.assets: List[Asset] = []

    def register(self, asset: Asset) -> None:
        self.assets.append(asset)
        print(f"  [Registered] {asset.asset_tag} — {asset.make} {asset.model} ({asset.asset_type})")

    def assign(self, asset_tag: str, user_email: str) -> bool:
        asset = self._find(asset_tag)
        if not asset or asset.status != AssetStatus.AVAILABLE:
            print(f"  [ERROR] Asset {asset_tag} not available for assignment")
            return False
        asset.status = AssetStatus.ASSIGNED
        asset.assigned_to = user_email
        asset.assigned_date = datetime.now()
        print(f"  [Assigned] {asset_tag} → {user_email}")
        return True

    def return_asset(self, asset_tag: str) -> bool:
        asset = self._find(asset_tag)
        if not asset:
            return False
        asset.status = AssetStatus.AVAILABLE
        asset.assigned_to = None
        asset.assigned_date = None
        print(f"  [Returned] {asset_tag} — available for reuse")
        return True

    def decommission(self, asset_tag: str) -> None:
        asset = self._find(asset_tag)
        if asset:
            asset.status = AssetStatus.DECOMMISSIONED
            print(f"  [Decommissioned] {asset_tag} — removed from active fleet")

    def refresh_report(self) -> List[Asset]:
        due = [a for a in self.assets if a.is_due_for_refresh and
               a.status not in (AssetStatus.DECOMMISSIONED,)]
        return due

    def warranty_report(self) -> List[Asset]:
        expiring = [a for a in self.assets
                    if a.is_warranty_active and
                    (a.warranty_expiry - datetime.now()).days <= 90]
        return expiring

    def fleet_summary(self) -> dict:
        by_status = {}
        for s in AssetStatus:
            by_status[s.value] = sum(1 for a in self.assets if a.status == s)
        return {"total": len(self.assets), **by_status}

    def _find(self, asset_tag: str) -> Optional[Asset]:
        return next((a for a in self.assets if a.asset_tag == asset_tag), None)


def demo():
    manager = AssetManager()

    now = datetime.now()
    assets = [
        Asset("RB-001", "laptop", "Apple", "MacBook Pro 14\"", "C02XG2YJMD6T",
              now - timedelta(days=180), warranty_years=3),
        Asset("RB-002", "laptop", "Dell", "XPS 15 9530", "DXPS9530-0042",
              now - timedelta(days=1300), warranty_years=3),
        Asset("RB-003", "laptop", "Apple", "MacBook Air M2", "FVFG3K7QQ6LV",
              now - timedelta(days=90), warranty_years=3),
        Asset("RB-004", "desktop", "Dell", "OptiPlex 7090", "DOPTI7090-001",
              now - timedelta(days=1500), warranty_years=3),
        Asset("RB-005", "monitor", "Dell", "UltraSharp 27\"", "DMON27-0101",
              now - timedelta(days=400), warranty_years=3),
    ]

    print("=== Red Bull London IT — Asset Lifecycle Manager ===\n")
    for a in assets:
        manager.register(a)

    print()
    manager.assign("RB-001", "j.smith@redbull.com")
    manager.assign("RB-003", "a.jones@redbull.com")

    print("\n--- Assets Due for Refresh (>3.5 years) ---")
    due = manager.refresh_report()
    if due:
        for a in due:
            print(f"  {a.asset_tag} — {a.make} {a.model} ({a.age_years:.1f} yrs)")
    else:
        print("  None")

    print("\n--- Fleet Summary ---")
    for k, v in manager.fleet_summary().items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    demo()
