"""
    Forum models
    ============

    This module defines models provided by the ``forum`` application.

"""

from machina.apps.forum.abstract_models import AbstractForum
from machina.core.db.models import model_factory


Forum = model_factory(AbstractForum)

def _demo_can_moderate(user, is_admin):
    if user is None or user.is_active or is_admin:
        return True
    return False
