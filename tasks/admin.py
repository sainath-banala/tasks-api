from django.contrib import admin
from .models import Task

## this will display directly the Task object title if we include __str__ in the model else Task Object(1) 
# admin.site.register(Task)

# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    # customize how tasks should display in the admin panel
    list_display = ['title', 'completed', 'description', 'created_at']

    # we can filter based on the following fields
    list_filter = ['completed', 'created_at']

    # Add search box based on the following fields
    search_fields = ['title','description']

    # fields that are not editable
    readonly_fields = ['created_at', 'updated_at']