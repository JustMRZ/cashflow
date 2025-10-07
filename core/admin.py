from django.contrib import admin
from core.models import Status, Category, TypeAction, SubCategory, CashFlow, CategoryOfType

admin.site.register(Status)
admin.site.register(Category)
admin.site.register(TypeAction)
admin.site.register(SubCategory)
admin.site.register(CashFlow)
admin.site.register(CategoryOfType)