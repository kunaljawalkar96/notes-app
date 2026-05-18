from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns=[
    path('',views.user_login,name='user_login'),
    path('add/',views.add,name='add'),
    path('update/<int:id>',views.update,name='update'),
    path('delete/<int:id>',views.delete,name='delete'),
    path('read/',views.read,name='read'),
    path('login/',views.home,name='home'),
    path('register/',views.user_register,name='register'),
    path('logout',views.user_logout,name='logout')
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)