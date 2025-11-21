from .tasks import sendEmailTask
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def sendEmail(request):
    counter = 0
    html_content = """
    <h1 style="color: #2e6c80;">Salve Israel</h1>
    <p>
        Israel permanece firme em seu direito de existir e se defender.<br>
    </p>
    <p><b>Não buscamos guerra</b>, buscamos segurança.<br>
    Apoiamos a criação de um Estado Palestino que surja de forma pacífica e livre do terrorismo.</p><br><hr><br>
    <span style="color: green;">A verdadeira paz só é possível quando o extremismo cessa e o diálogo prevalece.</span>
    </p>
    """
    while counter < 20:
        sendEmailTask.delay("Salve Israel", html_content, "matheusmichalskifc@gmail.com")
        counter += 1
    return JsonResponse({"status": "Email sent."})