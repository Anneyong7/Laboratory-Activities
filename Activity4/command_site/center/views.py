from django.http import JsonResponse


def status(request):
    return JsonResponse({
        "status": "online",
        "active_nodes": 8,
        "queue_depth": 3,
    })