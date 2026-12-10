from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("plants/", views.PlantListView.as_view(), name="plant-index"),
    path("plants/create/", views.PlantCreate.as_view(), name="plant-create"),
    path("plants/<int:plant_id>/", views.PlantDetailView.as_view(), name="plant-detail"),
    path("plants/<int:pk>/update/", views.PlantUpdate.as_view(), name="plant-update"),
    path("plants/<int:pk>/delete/", views.PlantDelete.as_view(), name="plant-delete"),

    # Watering CRUD (1:Many)
    path("plants/<int:plant_id>/waterings/create/", views.WateringCreate.as_view(), name="watering-create"),
    path("waterings/<int:pk>/update/", views.WateringUpdate.as_view(), name="watering-update"),
    path("waterings/<int:pk>/delete/", views.WateringDelete.as_view(), name="watering-delete"),

    path("accounts/signup/", views.signup, name="signup"),
]

