from rest_framework.pagination import PageNumberPagination

class CustomPageNumberPagination(PageNumberPagination):
    # Start with 10 items, allow client-sized pages, and prevent oversized responses.
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100
    