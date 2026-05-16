from django.urls import path

from news.views import (registration_view, login_view, dashboard_view,
                        create_post_view, delete_post_view, logout_view, post_detail_view, comment_view)

urlpatterns = [
    path('register/', registration_view, name='register'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('create_post/', create_post_view, name='create_post'),
    path('delete/<int:post_id>', delete_post_view, name='delete_post'),
    path('logout', logout_view, name='logout'),
    path('post/<int:post_id>', post_detail_view, name='post_detail'),
    path('comment/<int:post_id>', comment_view, name='comment')
]