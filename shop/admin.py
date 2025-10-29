from django.contrib import admin
from shop.models import Section,Product,Discount,Order,OrderLine

admin.site.register(Section)
# admin.site.register(Product)
# admin.site.register(Order)
# admin.site.register(OrderLine)

class ProductAdmin(admin.ModelAdmin):
      list_display = ('title','section','image','price','data')
      list_per_page = 2
      search_fields = ('title','cast')




class DiscountAdmin(admin.ModelAdmin):

    list_display = ('code','value_percent')
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
      list_display = ('id','display_products','name','discount','phone','email','address','notice',
                      'date_order','status'
      )
      fieldsets = (
          ('Информация о заказе',{
           'fields': ['need_delivery','discount']
          }),
          ('Информация о клиенте',{
           'fields':['name','phone','email','address'],
            'description': 'Контактная информация'
          }),
          ('Доставка и оплата', {
              'fields': ['data_send', 'status']
          }),
      )

      date_hierarchy = 'date_order'


class OrderLineAdmin(admin.ModelAdmin):
    list_display = ('order','product','price','count')

admin.site.register(Product,ProductAdmin)
admin.site.register(Discount,DiscountAdmin)
admin.site.register(OrderLine,OrderLineAdmin)


