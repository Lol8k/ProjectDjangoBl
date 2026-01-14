from django.shortcuts import HttpResponse

def hello(request):
    return HttpResponse("""<!DOCTYPE html>
<html lang="en">
<head>
 <meta charset="UTF-8">
 <title>Title</title>
</head>
<body>
<h1>Моё первое web-приложение</h1>
</body>
</html>""")
