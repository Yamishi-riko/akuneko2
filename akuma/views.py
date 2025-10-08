from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import (ListView, DetailView, CreateView, DeleteView, UpdateView,)
from .models import Akuma, Review


class ListAkumaView(LoginRequiredMixin, ListView):
    template_name = 'akuma/akuma_list.html'
    model = Akuma

class DetailAkumaView(LoginRequiredMixin, DetailView):
    template_name = 'akuma/akuma_detail.html'
    model = Akuma

class CreateAkumaView(LoginRequiredMixin, CreateView):
    template_name = 'akuma/akuma_create.html'
    model = Akuma
    fields = ('character','text', 'floor','kinds', 'thumbnail')
    success_url = reverse_lazy('list-akuma')

    def form_valid(self, form):
        form.instance.user = self.request.user

        return super().form_valid(form)

class DeleteAkumaView(LoginRequiredMixin, DeleteView):
    template_name = 'akuma/akuma_confirm_delete.html'
    model = Akuma
    success_url = reverse_lazy('list-akuma')

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)

        if obj.user !=self.request.user:
            raise PermissionDenied
        
        return obj
    
class UpdateAkumaView(LoginRequiredMixin, UpdateView):
    model = Akuma
    fields = ('character','text','floor','kinds', 'thumbnail')
    template_name = 'akuma/akuma_update.html'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)

        if obj.user !=self.request.user:
            raise PermissionDenied

        return obj

    def get_success_url(self):
        return reverse('detail-akuma', kwargs={'pk': self.object.id})


def index_view(request):
    object_list = Akuma.objects.all().order_by('-kinds', 'floor')
    return render(request, 'akuma/index.html',{'object_list': object_list})

class CreateReviewView(CreateView):
    model = Review
    fields = ('akuma', 'title', 'text', 'rate')
    template_name = 'akuma/review_form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['akuma'] = Akuma.objects.get(pk=self.kwargs['akuma_id'])


        return context

    def form_valid(self, form):
        form.instance.user = self.request.user

        return super().form_valid(form)

    def get_success_url(self):
        return reverse('detail-akuma', kwargs={'pk': self.object.akuma_id})

    
