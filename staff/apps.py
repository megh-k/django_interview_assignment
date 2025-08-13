from django.apps import AppConfig


class StaffConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'staff'

    # TODO: add ready() to add a permission group that adheres to princ of least priv that allows a RM to do their work, as currently a staff member has no perms set when logging in for the first time. They should have permission to:
    # - add/change/del docs
    # - add/change/del doc requests
    # - add/change clients (no del, in change, deactivate)
    # - add doc type
