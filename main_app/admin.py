from django.contrib import admin
from .models import Plant, Watering, CareTag

admin.site.register(Plant)
admin.site.register(Watering)
admin.site.register(CareTag)
