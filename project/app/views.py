from django.shortcuts import render
from .models import Practice

# Create your views here.
def home(request):
    return render(request,'home.html',)

def home1(request,pk):
    data1=Practice.objects.get(id=pk)
    data2={
                    "id":data1.id,
                    "name":data1.pra_name,
                    "email":data1.pra_email,
                    "image":data1.pra_img,
                    "resume":data1.pra_res,
                    "password":data1.pra_psw
                }
    return render(request,'home.html',{'data2':data2})




def about(request,pk):
    data1=Practice.objects.get(id=pk)
    data2={
                    "id":data1.id,
                    "name":data1.pra_name,
                    "email":data1.pra_email,
                    "image":data1.pra_img,
                    "resume":data1.pra_res,
                    "password":data1.pra_psw
                }
    return render(request,'about.html',{'data2':data2})

def firstfive(request):
    firstfive=Practice.objects.order_by('id')[5]
    return render(request,'showall.html',{'firstfive':firstfive,'showdata':'showdata'})

def showall(request,pk):
    data1=Practice.objects.get(id=pk)
    data2={
                    "id":data1.id,
                    "name":data1.pra_name,
                    "email":data1.pra_email,
                    "image":data1.pra_img,
                    "resume":data1.pra_res,
                    "password":data1.pra_psw
                }
    

    showdata=Practice.objects.all()
    return render(request,'showall.html',{'showdata':showdata,'data2':data2})


def dashboard(request,pk):
    data1=Practice.objects.get(id=pk)
    data2={
                    "id":data1.id,
                    "name":data1.pra_name,
                    "email":data1.pra_email,
                    "image":data1.pra_img,
                    "resume":data1.pra_res,
                    "password":data1.pra_psw
                }
    return render(request,'dashboard.html',{'data2':data2})


def registration(request):
    if request.method=='POST':
        print(request.method)
        print(request.POST)
        print(request.FILES)

        n=request.POST.get('name')
        e=request.POST.get('email')
        i=request.FILES.get('image')
        r=request.FILES.get('resume')
        p=request.POST.get('password')
        cp=request.POST.get('cpassword')

        print(n,e,i,r,p,cp)

        data=Practice.objects.filter(pra_email=e)
        if data:
            msg1="email is alredy exits"
            return render(request,'registration.html',{'key1':msg1})
        
        else:
            if p==cp:
                Practice.objects.create(pra_name=n,pra_email=e,pra_img=i,pra_res=r,pra_psw=p)
                msg2='registration done'
                return render(request,'login.html',{'key2':msg2})
            
            else:
                msg3='password and confirm password does not match'
                return render(request,'registration.html',{'key3':msg3})

    return render(request,'registration.html')


def login(request):
    if request.method=='POST':
        email1=request.POST.get('email')
        psw1=request.POST.get('password')

        user=Practice.objects.filter(pra_email=email1)
        if user:
            data1=Practice.objects.get(pra_email=email1)
            psw2=data1.pra_psw
            if psw1 == psw2:
                data2={
                    "id":data1.id,
                    "name":data1.pra_name,
                    "email":data1.pra_email,
                    "image":data1.pra_img,
                    "resume":data1.pra_res,
                    "password":data1.pra_psw
                }
                return render(request,'dashboard.html',{'data2':data2})
            else:
                msg4='password not match'
                return render(request,'login.html',{'key4':msg4})
            

        else:
            msg5='email not registrared'
            return render (request,'login.html',{'key5':msg5})



    return render(request,'login.html')
