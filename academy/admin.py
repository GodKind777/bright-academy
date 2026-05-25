from django.contrib import admin
from .models import AdmissionEnquiry, ContactMessage

@admin.register(AdmissionEnquiry)
class AdmissionAdmin(admin.ModelAdmin):
    list_display = ('student_name', 'parent_name', 'program', 'student_age', 'start_term', 'status', 'created_at')
    list_filter = ('status', 'program', 'start_term')
    search_fields = ('student_name', 'parent_name', 'parent_email')
    list_editable = ('status',)
    ordering = ('-created_at',)

@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')

admin.site.site_header = "Bright Academy Admin"
admin.site.site_title = "Bright Academy"
admin.site.index_title = "School Administration Portal"
