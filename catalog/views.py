from django.shortcuts import render

from typing import Any
from django.db.models.base import Model as Model
from django.db.models.query import QuerySet
from django.forms.models import BaseModelForm
from django.http import Http404, HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render, get_object_or_404
from catalog.models import Product, Category, Contacts
from django.views.generic import (
    CreateView,
    ListView,
    DetailView,
    UpdateView,
    DeleteView,
    TemplateView, View,
)
from django.urls import reverse, reverse_lazy
from catalog.forms import ModerProductForm, ProductForm
from django.forms import inlineformset_factory
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.cache import cache
from config import settings
from django.views.generic import TemplateView

from mailing.models import Mailing, Client
# from catalog.services import get_cached_blogs


class HomeView(TemplateView):
    template_name = 'catalog/prohome.html'

    def get_context_data(self, **kwargs):
        context_data = super().get_context_data(**kwargs)
        mailings = Mailing.objects.all()
        clients = Client.objects.all()
        context_data['all_mailings'] = mailings.count()
        context_data['active_mailings'] = mailings.filter(status=Mailing.STARTED).count()
        context_data['active_clients'] = clients.values('email').distinct().count()

        # context_data['random_blogs'] = get_cached_blogs().order_by('?')[:3]
        return context_data

class ProductListView(ListView):
    model = Product
    extra_context = {
        'title': 'Главная страница',
    }

    def get_context_data(self, **kwards):
        context_data = super().get_context_data(**kwards)
        context_data['user'] = self.request.user
        # context_data['categories'] = get_category_list()
        return context_data

    def get_queryset(self, *args, **kwargs):
        # QuerySet — это набор объектов из базы данных, который
        # может использовать фильтры для ограничения результатов
        queryset = super().get_queryset(*args, **kwargs)
        queryset = queryset.filter(is_active=True)
        return queryset


class ProductCreateView(CreateView):
    model = Product
    fields = ('name', 'description', 'price', 'image', 'category')
    success_url = reverse_lazy('catalog:list_product')

    def form_valid(self, form):
        print(self.request.user.id)
        new_product = form.save(commit=False)
        new_product.user = self.request.user
        new_product.publicated = True
        new_product.save()
        return super().form_valid(form)

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        # context['categories'] = get_category_list()
        return context


class ProductUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Product
    permission_required = 'catalog.change_product'

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if self.object.user != self.request.user and not self.request.user.is_staff:
            raise Http404
        return self.object

    def get_form_class(self) -> type[BaseModelForm]:
        if self.request.user.is_staff:
            return ModerProductForm
        else:
            return ProductForm

    def form_valid(self, form):
        formset = self.get_context_data()["formset"]
        self.object = form.save()
        self.object.save()
        if formset.is_valid():
            formset.instance = self.object
            formset.save()
            versions = Version.objects.filter(product=self.object)
            for item in versions:
                item.current = False
                item.save()
            last = sorted(versions, key=lambda x: x.add_date, reverse=True)
            print(last)
            last[0].current = True
            last[0].save()
        return super().form_valid(form)

    def get_context_data(self, **kwards):
        context_data = super().get_context_data(**kwards)
        ProductFormset = inlineformset_factory(
            Product, Version, form=VersionForm, extra=1
        )
        if self.request.method == "POST":
            context_data["formset"] = ProductFormset(
                self.request.POST, instance=self.object
            )
        else:
            context_data["formset"] = ProductFormset(instance=self.object)
        # context_data['categories'] = get_category_list()
        return context_data

    def get_success_url(self):
        return reverse("catalog:view", args=[self.kwargs.get("pk")])


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product

    def get_context_data(self, **kwargs: Any):
        context = super().get_context_data(**kwargs)
        # context['categories'] = get_category_list()
        if settings.CACHE_ENABLED:
            key = f'last_{self.object.pk}'
            last = cache.get(key)
            if last is None:
                list = self.object.version_set.all()
                last = sorted(list, key=lambda x: x.add_date, reverse=True)[0]
                cache.set(key, last)
        else:
            list = self.object.version_set.all()
            last = sorted(list, key=lambda x: x.add_date, reverse=True)[0]

        context["last"] = last
        return context


class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    success_url = reverse_lazy("catalog:index")
    permission_required = 'catalog.delete_product'

    def get_object(self, queryset=None):
        self.object = super().get_object(queryset)
        if self.object.user != self.request.user:
            raise Http404

        return self.object

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        # context['categories'] = get_category_list()
        return context


class CategoryListView(ListView):
    model = Category
    extra_context = {
        'title': 'Категории',
    }
    template_name = 'catalog/category_list.html'


class CategoryCreateView(CreateView):
    model = Category
    fields = ('name', 'description', 'image')
    success_url = reverse_lazy('catalog:list_category')

    def form_valid(self, form):
        self.object = form.save()
        self.object.user = self.request.user
        self.object.save()
        return super().form_valid(form)


class CategoryDetailView(DetailView):
    model = Category
    extra_context = {
        'title': 'Категория',
    }
    template_name = 'catalog/category_detail.html'


class CategoryUpdateView(UpdateView):
    model = Category
    fields = ('name', 'description')
    success_url = reverse_lazy('catalog:list_category')


class CategoryDeleteView(DeleteView):
    model = Category
    success_url = reverse_lazy('catalog:list_category')

    def form_invalid(self, form):
        response = super().form_invalid(form)
        if self.request.accepts('text/html'):
            return response
        else:
            return super().form_valid(form.errors)


class ContactsView(TemplateView):
    template_name = 'catalog/contacts.html'
    extra_context = {
        'title': 'Контакты',
    }

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            contact = Contacts.objects.get(name='Данила')
        except Contacts.DoesNotExist:
            contact = None  # или создайте новый объект, или передайте сообщение
        context['contacts'] = contact
        context['title'] = 'Контакты'
        return context

    def post(self, request, *args, **kwargs):
        # POST — это запрос, который используется для отправки данных
        # на сервер. Обычно он содержит в своём теле данные, которые
        # предполагается сохранить
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        Contacts.objects.create(name=name, phone=phone, message=message)
        print(f'name: {name}, phone: {phone}, message: {message}')
        return render(request, 'catalog/contacts.html', self.extra_context, {'contacts': Contacts.objects.get(pk=1)})


class ToggleActivity(View):
    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.is_active = not product.is_active
        product.save()
        return JsonResponse({'is_active': product.is_active})


class CheckoutView(TemplateView):
    template_name = 'catalog/checkout.html'
    extra_context = {'title': 'Оформление заказа'}


class SigninView(TemplateView):
    template_name = 'catalog/signin.html'
    extra_context = {'title': 'Войти'}


class ProductThanks(TemplateView):
    model = Product
    http_method_names = ["post"]

    def post(self, request, *args, **kwards):
        return render(request, "catalog/thanks.html")


class ProductAuth(TemplateView):
    model = Product
    http_method_names = ["post", "get"]

    def post(self, request, *args, **kwargs):
        return render(request, "catalog/need.html")

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        # context['categories'] = get_category_list()
        return context