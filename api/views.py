import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def add(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Only POST method allowed'}, status=405)

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    a = data.get('a')
    b = data.get('b')

    if a is None or b is None:
        return JsonResponse({'error': "Both 'a' and 'b' are required"}, status=400)

    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return JsonResponse({'error': "'a' and 'b' must be numbers"}, status=400)

    return JsonResponse({'result': a + b})
