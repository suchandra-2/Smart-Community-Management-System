from django.contrib import admin
from django.urls import path

from collection.views import home, payment_page, submit_payment, receipt_page, committee_dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('payment/', payment_page, name='payment_page'),
    path('submit-payment/', submit_payment, name='submit_payment'),
    path('receipt/<int:receipt_id>/', receipt_page, name='receipt_page'),
    path('committee-dashboard/', committee_dashboard, name='committee_dashboard'),
]