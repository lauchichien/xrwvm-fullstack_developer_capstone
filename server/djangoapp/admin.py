
from django.contrib import admin
from .models import CarMake, CarModel


# Display CarModel inside CarMake
class CarModelInline(admin.TabularInline):
    model = CarModel
    extra = 1


# Customize CarModel Admin
class CarModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'car_make', 'type', 'year', 'dealer_id')
    list_filter = ('type', 'year', 'car_make')
    search_fields = ('name', 'car_make__name')


# Customize CarMake Admin
class CarMakeAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    inlines = [CarModelInline]


# Register models
admin.site.register(CarMake, CarMakeAdmin)
admin.site.register(CarModel, CarModelAdmin)
