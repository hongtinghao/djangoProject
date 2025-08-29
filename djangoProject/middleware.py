import time
from django.utils.deprecation import MiddlewareMixin


class RequestTimingMiddleware(MiddlewareMixin):

    def process_request(self, request):
        request.start_time = time.time()

    def process_response(self, request, response):
        if hasattr(request, 'start_time'):
            duration = time.time() - request.start_time
            # 记录请求耗时
            print(f"Request to {request.path} took {duration:.2f} seconds")
            response['X-Request-Duration'] = f'{duration:.2f}s'

        return response