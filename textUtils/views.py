from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return render(request, "index.html")


def analyze(request):
    djtext = request.POST.get("text", "")
    print(djtext)

    #check boxes values
    removepunc = request.POST.get("removepunc", "off")
    uppercase = request.POST.get("uppercase", "off")
    oneline = request.POST.get("oneline", "off")
    spaceremover = request.POST.get("spaceremover", "off")
    charcount=request.POST.get("charcount", "off")

    analyzed = djtext
    purpose = ""
    char_count = 0

    if removepunc == "on":
        punctuations = """.,?!:;-()[]{}'" """
        temp = ""
        for char in analyzed:
            if char not in punctuations:
                temp = temp + char
        analyzed = temp
        purpose = purpose + " Removed Punctuation"

    if uppercase == "on":
        analyzed = analyzed.upper()
        purpose = purpose + " Uppercase"

    if oneline == "on":
        analyzed = " ".join(analyzed.splitlines())
        purpose = purpose + " One Line"

    if spaceremover == "on":
        temp = ""
        for char in analyzed:
            if char != " ":
                temp = temp + char
        analyzed = temp
        purpose = purpose + " Space Removed"

    if charcount == "on":
        char_count = len(analyzed)
        purpose = purpose + " Character Count"

    if purpose == "":
        purpose = "Original Text"

    params = {
        "purpose": purpose,
        "analyze_text": analyzed,
        "char_count": char_count,
        "show_char_count": charcount == "on",
    }
    return render(request, "analyze.html", params)


def navigation(request):
    html = """
    <h2>NAVIGATION BAR</h2>
    <a href="http://www.youtube.com">YouTube</a><br>
    <a href="http://www.facebook.com">Facebook</a><br>
    <a href="http://www.instagram.com">Instagram</a>
    """
    return HttpResponse(html)
