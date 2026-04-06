"""
New Starter IT Onboarding Automation
Demonstrates provisioning workflow for Red Bull's London office.
"""
from dataclasses import dataclass, field
from datetime import datetime
from typing import List


@dataclass
class NewStarter:
    full_name: str
    email: str
    department: str
    job_title: str
    start_date: str
    manager_email: str
    device_preference: str = "macbook"  # macbook / windows-laptop


@dataclass
class OnboardingChecklist:
    starter: NewStarter
    steps_completed: List[str] = field(default_factory=list)
    steps_pending: List[str] = field(default_factory=list)
    completed_at: dict = field(default_factory=dict)


class OnboardingFlow:
    """
    Automates IT provisioning steps for new Red Bull starters.
    """

    DEPT_APPS = {
        "Marketing":    ["Adobe Creative Cloud", "Monday.com", "Salesforce", "Slack", "Teams"],
        "Technology":   ["GitHub", "AWS Console", "Jira", "Confluence", "Slack", "Teams"],
        "Operations":   ["SAP", "ServiceNow", "Slack", "Teams", "SharePoint"],
        "Sales":        ["Salesforce", "HubSpot", "Slack", "Teams", "Office365"],
        "HR":           ["Workday", "BambooHR", "Slack", "Teams", "Office365"],
    }

    STANDARD_PROVISIONING = [
        "Create Active Directory account",
        "Assign Microsoft 365 E3 licence",
        "Configure email account",
        "Add to department distribution lists",
        "Set up Okta SSO profile",
        "Configure MFA (Microsoft Authenticator)",
        "Assign device from asset pool",
        "Enrol device in Intune/Jamf",
        "Install standard software bundle",
        "Configure VPN access",
        "Create IT welcome pack",
        "Schedule 1:1 IT induction",
    ]

    def run(self, starter: NewStarter) -> OnboardingChecklist:
        checklist = OnboardingChecklist(starter=starter)
        print(f"\n--- Onboarding: {starter.full_name} | {starter.job_title} | {starter.start_date} ---")

        for step in self.STANDARD_PROVISIONING:
            print(f"  ✓ {step}")
            checklist.steps_completed.append(step)
            checklist.completed_at[step] = datetime.now().strftime("%H:%M:%S")

        # Dept-specific apps
        dept_apps = self.DEPT_APPS.get(starter.department, [])
        if dept_apps:
            print(f"\n  Department-specific apps ({starter.department}):")
            for app in dept_apps:
                step = f"Provision {app}"
                print(f"  ✓ {step}")
                checklist.steps_completed.append(step)

        # Device-specific
        if starter.device_preference == "macbook":
            print("  ✓ Configure Jamf enrolment + FileVault encryption")
            checklist.steps_completed.append("Jamf enrolment + FileVault")
        else:
            print("  ✓ Configure Intune enrolment + BitLocker encryption")
            checklist.steps_completed.append("Intune enrolment + BitLocker")

        print(f"\n  [Complete] {len(checklist.steps_completed)} steps completed for {starter.full_name}")
        print(f"  [Notify] Welcome email sent to {starter.email} with IT setup guide")
        print(f"  [Notify] IT induction booked for {starter.start_date}")

        return checklist


def demo():
    flow = OnboardingFlow()

    starters = [
        NewStarter("Alex Turner", "a.turner@redbull.com", "Technology",
                   "IT Support Specialist", "2026-04-14",
                   "manager@redbull.com", "macbook"),
        NewStarter("Priya Sharma", "p.sharma@redbull.com", "Marketing",
                   "Brand Manager", "2026-04-14",
                   "brand.director@redbull.com", "macbook"),
        NewStarter("Tom Walsh", "t.walsh@redbull.com", "Operations",
                   "Operations Analyst", "2026-04-21",
                   "ops.lead@redbull.com", "windows-laptop"),
    ]

    print("=== Red Bull London — IT Onboarding Automation ===")
    for starter in starters:
        flow.run(starter)


if __name__ == "__main__":
    demo()
