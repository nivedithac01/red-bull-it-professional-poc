"""
Red Bull IT Professional POC — Demo Runner
"""
from asset_lifecycle.asset_manager import demo as asset_demo
from onboarding_automation.onboarding_flow import demo as onboarding_demo
from endpoint_monitor.health_monitor import demo as monitor_demo


if __name__ == "__main__":
    print("=" * 60)
    print("  RED BULL LONDON — IT PROFESSIONAL POC")
    print("=" * 60)
    print()
    asset_demo()
    print()
    onboarding_demo()
    print()
    monitor_demo()
    print("\nDemo complete.")
