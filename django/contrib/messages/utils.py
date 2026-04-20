from django.conf import settings
from django.contrib.messages import constants


def get_level_tags():
    """
    Return the message level tags.
    """
    tags = {
        **getattr(settings, "MESSAGE_TAGS", {}),
        **constants.DEFAULT_TAGS,
    }
    return tags
