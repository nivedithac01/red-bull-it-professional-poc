"""
Endpoint Health Monitor
Demonstrates proactive device monitoring for Red Bull's mixed Windows/macOS fleet.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import List
from enum import Enum


class HealthStatus(Enum):
    HEALTHY = "healthy"
    WARNING = "warning"
    CRITICAL = "critical"


@dataclass
class EndpointHealth:
    hostname: str
    platform: str       # windows / macos
    user: str
    cpu_pct: float
    memory_pct: float
    disk_free_gb: float
    last_reboot_days: int
    pending_updates: int
    battery_pct: float   # -1 if desktop
    vpn_connected: bool

    @property
    def status(self) -> HealthStatus:
        if (self.cpu_pct > 90 or self.memory_pct > 90 or
                self.disk_free_gb < 5 or self.pending_updates > 10):
            return HealthStatus.CRITICAL
        elif (self.cpu_pct > 75 or self.memory_pct > 75 or
              self.disk_free_gb < 15 or self.pending_updates > 3 or
              self.last_reboot_days > 14 or
              (self.battery_pct != -1 and self.battery_pct < 20)):
            return HealthStatus.WARNING
        return HealthStatus.HEALTHY

    def alerts(self) -> List[str]:
        issues = []
        if self.cpu_pct > 90:
            issues.append(f"High CPU: {self.cpu_pct:.0f}%")
        elif self.cpu_pct > 75:
            issues.append(f"Elevated CPU: {self.cpu_pct:.0f}%")
        if self.memory_pct > 90:
            issues.append(f"Critical RAM: {self.memory_pct:.0f}%")
        elif self.memory_pct > 75:
            issues.append(f"High RAM: {self.memory_pct:.0f}%")
        if self.disk_free_gb < 5:
            issues.append(f"Disk critically low: {self.disk_free_gb:.1f}GB free")
        elif self.disk_free_gb < 15:
            issues.append(f"Disk low: {self.disk_free_gb:.1f}GB free")
        if self.pending_updates > 10:
            issues.append(f"Critical: {self.pending_updates} pending updates")
        elif self.pending_updates > 3:
            issues.append(f"{self.pending_updates} pending updates")
        if self.last_reboot_days > 14:
            issues.append(f"No reboot in {self.last_reboot_days} days")
        if self.battery_pct != -1 and self.battery_pct < 20:
            issues.append(f"Low battery: {self.battery_pct:.0f}%")
        return issues


class HealthMonitor:
    def scan(self, endpoints: List[EndpointHealth]) -> None:
        icons = {HealthStatus.HEALTHY: "✓", HealthStatus.WARNING: "⚠", HealthStatus.CRITICAL: "✗"}
        print("=== Red Bull London — Endpoint Health Monitor ===\n")
        for ep in endpoints:
            icon = icons[ep.status]
            print(f"  {icon} {ep.hostname:20s} ({ep.platform:7s}) — {ep.status.value.upper()}")
            for alert in ep.alerts():
                print(f"      → {alert}")

        total = len(endpoints)
        healthy = sum(1 for e in endpoints if e.status == HealthStatus.HEALTHY)
        warning = sum(1 for e in endpoints if e.status == HealthStatus.WARNING)
        critical = sum(1 for e in endpoints if e.status == HealthStatus.CRITICAL)
        print(f"\nFleet: {total} total | {healthy} healthy | {warning} warnings | {critical} critical")


def demo():
    endpoints = [
        EndpointHealth("rb-mac-001", "macos", "a.turner@redbull.com",
                       45.2, 62.1, 120.5, 3, 1, 85.0, True),
        EndpointHealth("rb-win-007", "windows", "t.walsh@redbull.com",
                       82.0, 78.5, 12.3, 18, 5, -1, True),
        EndpointHealth("rb-mac-015", "macos", "p.sharma@redbull.com",
                       91.5, 88.0, 3.2, 7, 12, 15.0, False),
        EndpointHealth("rb-win-003", "windows", "ops@redbull.com",
                       35.0, 55.0, 85.0, 5, 0, -1, True),
        EndpointHealth("rb-mac-022", "macos", "sales@redbull.com",
                       60.0, 70.0, 45.0, 2, 2, 72.0, True),
    ]

    monitor = HealthMonitor()
    monitor.scan(endpoints)


if __name__ == "__main__":
    demo()
