from django.shortcuts import render
from rest_framework.decorators import api_view
from .serializers import RegistrationSerializer
from django.shortcuts import redirect

def success(request):
    return render(request,"success.html")
# Create your views here.
@api_view(["GET", "POST"])
def Register_Form(request):

    if request.method == "POST":

        serializers = RegistrationSerializer(data=request.data)

        if serializers.is_valid():

            serializers.save()
            

            return redirect(
                
                "success"
            )
        else:
            print(serializers.errors)

        # return render(
        #     request,
        #     "Form.html",
        #     {
        #         "errors": serializers.errors
        #     }
        # )

    return render(request, "Form.html")