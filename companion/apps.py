from django.apps import AppConfig


class CompanionConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "companion"

def ready(self):
        # This line imports our orchestrator, causing it to load the models
        # into memory as soon as the Django app starts.
        import companion.ai_orchestrator