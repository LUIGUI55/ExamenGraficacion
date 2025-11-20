from django.contrib import admin
from .models import YourModelName  # Asegúrate de reemplazar 'YourModelName' con el nombre de tu modelo

class YourModelAdmin(admin.ModelAdmin):
    list_display = ('field1', 'field2', 'field3')  # Reemplaza con los campos que deseas mostrar
    search_fields = ('field1', 'field2')  # Reemplaza con los campos que deseas que sean buscables

admin.site.register(YourModelName, YourModelAdmin)