from django.http import JsonResponse


def test_accounts(request):
    return JsonResponse({
        "message": "Accounts app is working!"
    })