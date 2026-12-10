from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy, reverse
from .models import Plant, Watering


def home(request):
    return render(request, "home.html")


class PlantListView(LoginRequiredMixin, ListView):
    model = Plant
    template_name = "plants/index.html"
    context_object_name = "plants"

    def get_queryset(self):
        return Plant.objects.filter(user=self.request.user)


class PlantDetailView(LoginRequiredMixin, DetailView):
    model = Plant
    template_name = "plants/detail.html"
    context_object_name = "plant"
    pk_url_kwarg = "plant_id"


class PlantCreate(LoginRequiredMixin, CreateView):
    model = Plant
    fields = ["name", "species", "description", "sunlight", "care_tags"]
    template_name = "plants/plant_form.html"
    success_url = reverse_lazy("plant-index")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class PlantUpdate(LoginRequiredMixin, UpdateView):
    model = Plant
    fields = ["name", "species", "description", "sunlight", "care_tags"]
    template_name = "plants/plant_form.html"
    success_url = reverse_lazy("plant-index")


class PlantDelete(LoginRequiredMixin, DeleteView):
    model = Plant
    success_url = reverse_lazy("plant-index")
    template_name = "plants/plant_confirm_delete.html"


class WateringCreate(LoginRequiredMixin, CreateView):
    model = Watering
    fields = ["date", "amount_ml", "notes"]
    template_name = "plants/watering_form.html"

    def form_valid(self, form):
        form.instance.plant_id = self.kwargs["plant_id"]
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("plant-detail", kwargs={"plant_id": self.kwargs["plant_id"]})


class WateringUpdate(LoginRequiredMixin, UpdateView):
    model = Watering
    fields = ["date", "amount_ml", "notes"]
    template_name = "plants/watering_form.html"

    def get_success_url(self):
        return reverse("plant-detail", kwargs={"plant_id": self.object.plant.id})


class WateringDelete(LoginRequiredMixin, DeleteView):
    model = Watering
    template_name = "plants/watering_confirm_delete.html"

    def get_success_url(self):
        return reverse("plant-detail", kwargs={"plant_id": self.object.plant.id})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})
