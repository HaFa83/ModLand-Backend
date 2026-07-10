from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)          # اسم محصول
    price = models.IntegerField()                    # قیمت (تومان)
    description = models.TextField()                 # توضیحات کامل
    image_url = models.URLField(blank=True, null=True)  # لینک عکس
    stock = models.IntegerField(default=0)           # موجودی انبار
    created_at = models.DateTimeField(auto_now_add=True)  # تاریخ ثبت

    def __str__(self):
        return self.name
