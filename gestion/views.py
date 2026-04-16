from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Cliente
from django.contrib.auth.mixins import LoginRequiredMixin

#CRUD

class ClienteListView(LoginRequiredMixin,ListView):
    model = Cliente
    template_name = 'gestion/cliente_list.html'
    context_object_name = 'clientes'

class ClienteCreateView(LoginRequiredMixin,CreateView):
    model = Cliente
    template_name = 'gestion/cliente_form.html'
    fields = ['nombre', 'email', 'edad']
    success_url = reverse_lazy('cliente_list')

class ClienteUpdateView(LoginRequiredMixin,UpdateView):
    model = Cliente
    template_name = 'gestion/cliente_form.html'
    fields = ['nombre', 'email', 'edad']
    success_url = reverse_lazy('cliente_list')

class ClienteDeleteView(LoginRequiredMixin,DeleteView):
    model = Cliente
    template_name = 'gestion/cliente_confirm_delete.html'
    success_url = reverse_lazy('cliente_list')