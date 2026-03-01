from django.apps import AppConfig


class ShoeConfig(AppConfig):
    name = 'shoe'

    def ready(self):
        from . import signals
