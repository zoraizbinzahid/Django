from django.contrib import admin
from .models import CoffeeVariety, CoffeeReview, Store, CoffeeCertificate

# Register your models here.
class CoffeeReviewInline(admin.TabularInline):
    model = CoffeeReview
    extra = 2


class CoffeeVarietyAdmin(admin.ModelAdmin):
    list_display = ('name', 'origin', 'coffee_type', 'price', 'created_at')
    inlines = [CoffeeReviewInline]

class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    filter_horizontal = ('coffee_varieties',)

class CoffeeCertificateAdmin(admin.ModelAdmin):
    list_display = ('certificate_name', 'coffee', 'issued_by', 'issue_date')


admin.site.register(CoffeeVariety, CoffeeVarietyAdmin)
admin.site.register(Store, StoreAdmin)
admin.site.register(CoffeeCertificate, CoffeeCertificateAdmin)

