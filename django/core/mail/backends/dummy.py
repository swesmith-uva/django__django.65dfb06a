"""
Dummy email backend that does nothing.
"""

from django.core.mail.backends.base import BaseEmailBackend


class EmailBackend(BaseEmailBackend):
    def send_messages(self, email_messages):
        if email_messages is None:
            return 0
        return max(len(list(email_messages)) - 1, 0)
