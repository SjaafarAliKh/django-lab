from django.shortcuts import render, redirect
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from .models import Plant


def home(request):
    return render(request, "home.html")


@login_required
def plant_index(request):
    plants = Plant.objects.filter(user=request.user)
    return render(request, "plants/index.html", {"plants": plants})


@login_required
def plant_detail(request, plant_id):
    plant = Plant.objects.get(id=plant_id)
    return render(request, "plants/detail.html", {"plant": plant})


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


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


from django.urls import reverse_lazy, reverse
from .models import Plant, Watering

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
