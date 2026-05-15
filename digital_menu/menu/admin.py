from django.contrib import admin
from django.template.response import TemplateResponse
from .models import Category, MenuItem, Order


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name"]


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "available"]
    list_filter = ["available", "category"]
    search_fields = ["name"]


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'item', 'quantity', 'status']
    list_filter = ['status']
    list_editable = ['status'] 


admin.site.site_header = "Restaurant Dashboard"
admin.site.site_title = "Restaurant Admin"
admin.site.index_title = "Dashboard"


# CUSTOM ADMIN DASHBOARD

def custom_admin_index(request, extra_context=None):

    total_orders = Order.objects.count()

    available_items = MenuItem.objects.filter(
        available=True
    ).count()

    pending_orders = Order.objects.filter(
        status="Pending"
    ).count()

    menu_items = MenuItem.objects.all()

    recent_orders = Order.objects.all().order_by(
        "-created_at"
    )[:5]

    context = {
        "total_orders": total_orders,
        "available_items": available_items,
        "pending_orders": pending_orders,
        "menu_items": menu_items,
        "recent_orders": recent_orders,
    }

    return TemplateResponse(
        request,
        "admin/index.html",
        context,
    )

admin.site.index = custom_admin_index