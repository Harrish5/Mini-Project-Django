from django.shortcuts import render,redirect
from .models import UsersData
from django.http import HttpResponse

# Create your views here.
def LoginPage(request):
    return render(request,"./index.html")

def SignUpPage(request):
    return render(request,"./signup.html")

def InsertRecords(request):
    UserName=request.POST['name']
    UserPhone=int(request.POST['phone'])
    UserEmail=request.POST['email']
    UserPassword=request.POST['pass']
    UserConfirmPassword=request.POST['confirm']

    # Phone Validation
    PhoneFlag=False
    if 6000000000<=UserPhone<=9999999999:
        PhoneFlag=True 

    # Email Validation
    EmailFlag=False
    Count=0
    UpperCount=0
    for char in UserEmail:
        if char=='@':
            Count+=1
        if char.isupper():
            UpperCount+=1
    if Count==1 and UpperCount==0:
        EmailFlag=True 

    # Password Validation
    PasswordFlag=False 
    Upper=0
    Lower=0
    Num=0
    Special=0
    for char in UserPassword:
        if char.isupper():
            Upper+=1
        elif char.islower():
            Lower+=1
        elif char.isdigit():
            Num+=1
        else:
            Special+=1
    if 8<=len(UserPassword)<=16 and Upper>=1 and Lower>=1 and Num>=1 and Special>=1:
        PasswordFlag=True 
    
    # Confirm Password Validation
    ConfirmFlag=False 
    if UserPassword==UserConfirmPassword:
        ConfirmFlag=True 

    # Final Validation
    if PhoneFlag==True and EmailFlag==True and PasswordFlag==True and ConfirmFlag==True:
        obj=UsersData()
        obj.Name=UserName
        obj.Phone=UserPhone
        obj.Email=UserEmail
        obj.Password=UserPassword
        obj.save()

        return render(request,"./success.html",context={'name':UserName})
    else:
        return render(request,"./signup.html",context={'error':'Invalid User Details...'})


def RedirectToLogin(request):
    return redirect("redirectlogin")

def PhoneValidationPage(request):
    return render(request,"./phonevalidation.html")

def PasswordUpdatePage(request):
    UserPhone=int(request.POST['phone'])
    if 6000000000<=UserPhone<=9999999999:
        try:
            obj=UsersData.objects.get(Phone=UserPhone)
            return render(request,"./updatepassword.html",context={'id':obj.id})
        except:
            return render(request,"./phonevalidation.html",context={'error':'Invalid User. Your data does not exist...'})
    else:
        return render(request,"./phonevalidation.html",context={'error':'Invalid Phone Number'})
    

def PasswordValidation(request,id):
    UserPassword=request.POST['pass']
    UserConfirmPassword=request.POST['confirm']
    obj=UsersData.objects.get(id=id)
    obj.Password=UserPassword
    obj.save()
    return HttpResponse("Password Updated....")
  
def FinalLoginPage(request):
    Username=request.POST['username']
    Password=request.POST['password']
    try:
        obj=UsersData.objects.get(Email=Username)
        if obj.Password==Password:
            return render(request,"./loginpage.html")
        else:
            return render(request,"./index.html",context={'error':"Incorrect Password..."})
    except:
         return render(request,"./index.html",context={'error':"Invalid User"})
        
    






