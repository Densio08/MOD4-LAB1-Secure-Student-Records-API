import logging
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django_ratelimit.decorators import ratelimit

logger = logging.getLogger('payment_security')

@csrf_exempt
@ratelimit(key='ip', rate='5/m', block=False) # block=False so we can log it ourselves!
def secure_payment_login(request):
    # Check if the user has been rate-limited
    is_limited = getattr(request, 'limited', False)
    
    if is_limited:
        # Part D: Secure Logging action
        client_ip = request.META.get('REMOTE_ADDR')
        logger.warning(f"Multiple failed/excessive login attempts detected from IP: {client_ip}")
        return JsonResponse({"error": "Rate limit exceeded. Try again in a minute."}, status=429)

    if request.method == 'POST':
        # Simulated authentication logic would go here
        return JsonResponse({"message": "Authentication successful."}, status=200)
        
    return JsonResponse({"error": "Method not allowed"}, status=405)