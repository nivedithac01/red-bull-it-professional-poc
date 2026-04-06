# Red Bull IT Professional POC

A Python IT operations toolkit demonstrating enterprise IT skills for a global brand's London office.

## Overview

This proof-of-concept project demonstrates core competencies for the **IT Professional** role at **Red Bull**, including:

- **Asset Lifecycle Management** — IT asset inventory tracking and lifecycle automation
- **Onboarding Automation** — New starter IT provisioning workflow
- **Endpoint Monitor** — Windows/macOS device health monitoring dashboard

## Tech Stack

- Python 3.10+
- Simulated integrations: Microsoft Intune, Jamf, Active Directory, Microsoft 365

## Project Structure

```
red-bull-it-professional-poc/
├── asset_lifecycle/        # IT asset inventory and lifecycle management
│   └── asset_manager.py
├── onboarding_automation/  # New starter provisioning workflow
│   └── onboarding_flow.py
├── endpoint_monitor/       # Device health monitoring
│   └── health_monitor.py
├── main.py                 # Demo runner
├── requirements.txt
└── README.md
```

## Running the Demo

```bash
pip install -r requirements.txt
python main.py
```

## Relevance to Red Bull

Red Bull's London office requires comprehensive IT support across a mixed Windows/macOS environment. This POC demonstrates:
- IT asset lifecycle tracking from procurement to decommission
- Automated onboarding/offboarding workflows with M365 and AD integration
- Endpoint health monitoring for proactive issue detection
- Python automation for IT operations efficiency
