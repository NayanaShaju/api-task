from django.urls import path
from . import views

urlpatterns = [
    path('',views.post_task),
    path('get_task/',views.get_task),
    path('del_task/<int:id>',views.del_task),
    path('put_task/<int:id>',views.put_task),
    path('patch_task/<int:id>',views.patch_task),
]