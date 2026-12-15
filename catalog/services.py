

# from django.conf import settings
# from django.core.cache import cache
# from django.shortcuts import render
#
# from config import settings
# from django.core.cache import cache
# from catalog.models import Category
#
# from blog.models import Blog
#
#
# def get_cached_blogs():
#     if settings.CACHE_ENABLED:
#         key = 'blog_list'
#         blog_list = cache.get(key)
#         if blog_list is None:
#             blog_list = Blog.objects.all()
#             cache.set(key, blog_list)
#     else:
#         blog_list = Blog.objects.all()
#
#     return blog_list
#
#
# def get_category_list():
#     if settings.CACHE_ENABLED:
#         key = 'categories'
#         categories = cache.get(key)
#         if categories is None:
#             categories = Category.objects.all()
#             cache.set(key, categories)
#     else:
#         categories = Category.objects.all()
#     return categories
#
#
# def fetch_contacts_page(request):
#     cache_key = 'contacts_page'
#     cached_response = cache.get(cache_key)
#     if cached_response:
#         print("Кэшированная версия используется")
#         return cached_response
#
#     print("Создаётся новый ответ, кэш ещё не установлен")
#     # Здесь ты делаешь реальные запросы или собираешь данные
#     context = {
#         'title': 'Контакты'
#     }
#     response = render(request, 'catalog/contacts.html', context)
#     cache.set(cache_key, response, 60 * 15)
#     return response
#
# def get_cached_data(cache_key):
#     """
#     Получает из кеша данные по ключу.
#     Возвращает None, если данных нет.
#     """
#     return cache.get(cache_key)
#
# def set_cached_data(cache_key, data, timeout=60*15):
#     """
#     Сохраняет данные в кеш по ключу на заданный таймаут.
#     """
#     cache.set(cache_key, data, timeout)

