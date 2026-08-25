"""Optional Outlook notification for completed ML experiments.

This module is Windows-only because it uses the local Microsoft Outlook
installation through pywin32. The recipient is supplied explicitly or via the
FRAUD_ALERT_EMAIL environment variable; no personal address is stored in code.
"""

import os
from pathlib import Path

try:
    import win32com.client
except ImportError:  # Allows the rest of the project to run on non-Windows OSes.
    win32com = None


class OutlookAlert:
    """Send an optional completion email with generated evaluation plots."""

    def __init__(self) -> None:
        self.outlook = None
        if win32com is None:
            return

        try:
            self.outlook = win32com.client.Dispatch("Outlook.Application")
        except Exception:
            self.outlook = None

    def send_analysis_complete(self, plots_dir="results/plots", recipient=None) -> bool:
        """Send an experiment-complete message.

        Args:
            plots_dir: Directory containing generated plots.
            recipient: Destination email. Falls back to FRAUD_ALERT_EMAIL.

        Returns:
            True when the email is sent successfully, otherwise False.
        """
        recipient = recipient or os.getenv("FRAUD_ALERT_EMAIL")
        if not recipient:
            print("Email notification skipped: no recipient configured.")
            return False

        if self.outlook is None:
            print("Email notification skipped: Microsoft Outlook/pywin32 unavailable.")
            return False

        attachments = [
            "roc_curve.png",
            "confusion_matrix.png",
            "precision_recall_curve.png",
        ]

        try:
            email = self.outlook.CreateItem(0)
            email.To = recipient
            email.Subject = "Fraud Detection ML Analysis Completed"
            email.Body = (
                "The machine learning analysis has completed successfully. "
                "Available evaluation charts are attached."
            )

            plots_path = Path(plots_dir)
            for filename in attachments:
                file_path = (plots_path / filename).resolve()
                if file_path.exists():
                    email.Attachments.Add(str(file_path))

            email.Send()
            print(f"Completion email sent to {recipient}.")
            return True
        except Exception as exc:
            print(f"Email notification failed: {exc}")
            return False
