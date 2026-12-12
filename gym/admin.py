import csv
from django.contrib import admin
from django.http import HttpResponse
from .models import Enquiry, LoginRecord

@admin.action(description="Download selected as CSV")
def export_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="enquiries.csv"'
    writer = csv.writer(response)
    writer.writerow(["Name", "Phone", "Plan", "Status", "Date"])
    for e in queryset:
        name = "'" + e.name if e.name.startswith(("=", "+", "-", "@")) else e.name
        writer.writerow([name, e.phone, e.plan, e.status, e.created.date()])
    return response

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "plan", "status", "created")
    list_editable = ("status",)
    list_filter = ("status", "plan", "created")
    search_fields = ("name", "phone")
    actions = [export_csv]

@admin.register(LoginRecord)
class LoginRecordAdmin(admin.ModelAdmin):
    list_display = ("username", "event", "ip", "time")
    list_filter = ("event", "time")
    search_fields = ("username",)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
from .models import Member
admin.site.register(Member)