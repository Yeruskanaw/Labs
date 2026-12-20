
"""Simulated SOC security alerts and read-only tools."""

ALERTS = [
    {
        "id": 101,
        "type": "Brute Force",
        "severity": "high",
        "status": "open",
        "description": "Multiple failed login attempts."
    },
    {
        "id": 102,
        "type": "Phishing",
        "severity": "high",
        "status": "open",
        "description": "Suspicious email reported."
    },
    {
        "id": 103,
        "type": "Suspicious Login",
        "severity": "medium",
        "status": "investigating",
        "description": "Login from an unusual location."
    },
    {
        "id": 104,
        "type": "Port Scan",
        "severity": "medium",
        "status": "open",
        "description": "Unusual network scanning activity."
    },
    {
        "id": 105,
        "type": "Policy Violation",
        "severity": "low",
        "status": "closed",
        "description": "Minor security policy violation."
    }
]


def get_alerts_by_severity(severity: str) -> dict:
    """Return security alerts matching high, medium or low severity."""
    severity = severity.strip().lower()

    if severity not in ("high", "medium", "low"):
        return {"error": "Invalid severity. Use high, medium or low."}

    matches = [
        alert for alert in ALERTS
        if alert["severity"] == severity
    ]

    return {
        "severity": severity,
        "count": len(matches),
        "alerts": matches
    }


def get_alert_details(alert_id: int) -> dict:
    """Return details of a security alert by its ID."""
    for alert in ALERTS:
        if alert["id"] == alert_id:
            return alert

    return {"error": "Alert not found."}


def get_alert_summary() -> dict:
    """Return the total number of alerts and severity distribution."""
    return {
        "total": len(ALERTS),
        "high": sum(a["severity"] == "high" for a in ALERTS),
        "medium": sum(a["severity"] == "medium" for a in ALERTS),
        "low": sum(a["severity"] == "low" for a in ALERTS)
    }
