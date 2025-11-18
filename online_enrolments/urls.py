from django.urls import path
from . import views

urlpatterns = [
    path('home/',views.studentback, name="studentback"),
    path('register/',views.register_user, name="register"),
    path('login/',views.login_user, name="login"),
    path('logout/',views.logout_user, name="logout"),
    path('dashboard/',views.dashboard, name="dashboard"),

    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('home1/',views.studentback1, name="studentback1"),
    path('Profile/',views.Profile, name="Profile"),
    path('Dept/',views.Dept, name="Dept"),
    path('Cons/',views.Cons, name="Cons"),
    path('School/',views.Schoo, name="School"),
    path('Achive/',views.ach, name="Achive"),
]

