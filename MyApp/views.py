import json

from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
from MyApp.models import *


def login(request):
    return render(request,"addd.html")
    # return render(request,"Parent/aindex.html")

def login_post(request):
    uname = request.POST['textfield']
    pwd = request.POST['textfield2']

    l=Login.objects.filter(username=uname,password=pwd)
    if l.exists():
        o = Login.objects.get(username=uname, password=pwd)
        request.session['lid']=o.id
        if o.type=='admin':
            return HttpResponse('<script>alert("login ok");window.location="/MyApp/adminhome/"</script>')
        elif o.type=='parent':
            return HttpResponse('<script>alert("login ok");window.location="/MyApp/parent_home/"</script>')

        else :
            return HttpResponse('<script>alert("invaild user");window.location="/MyApp/login/"</script>')
    else :
        return HttpResponse('<script>alert("wrong username or password");window.location="/MyApp/login/"</script>')


def adminhome(request):
    return render(request,"adminn/admin_home.html")

def changepassword(request):
    return render(request,"adminn/Change Password.html")

def changepassword_post(request):
    newpwd = request.POST['newpwd']
    cfmpwd = request.POST['cfmpwd']
    oldpwd = request.POST['oldpwd']

    lid=request.session['lid']
    l=Login.objects.get(id=lid)
    if l.password==oldpwd:
        if newpwd==cfmpwd:
            Login.objects.filter(id=lid).update(password=cfmpwd)
            return HttpResponse('<script>alert("Password Changed");window.location="/MyApp/login/"</script>')
        else    :
            return HttpResponse('<script>alert("New Password and Confirm Password Mismatch");window.location="/MyApp/login/"</script>')
    else :
        return HttpResponse('<script>alert("old Password and New Password mismatch");window.location="/MyApp/login/"</script>')

#

def Reviewapp(request):
    data=Review.objects.all()
    return render(request,"adminn/Review app.html",{"data":data})

def Reviewapp_post(request):
     From = request.POST['textfield']
     To = request.POST['textfield2']
     data = Review.objects.filter(date__range=[From,To])
     return render(request, "adminn/Review app.html", {"data": data})


def Viewblockparent(request):
    k = Parent.objects.filter(status='blocked')
    return render(request,"adminn/View block parent.html",{'data':k})

def Viewblockparrent_post(request):
    Search = request.POST['textfield']
    k = Parent.objects.filter(status='blocked',name__icontains=Search)
    return render(request,"adminn/View block parent.html",{'data':k})

def Viewunblockparent(request):
    k = Parent.objects.filter(status='Unblock')
    return render(request,"adminn/View unblock parent.html",{'data':k})

def Viewunblockparrent_post(request):
    Search = request.POST['textfield']
    k = Parent.objects.filter(status='blocked',name__icontains=Search)
    return render(request,"adminn/View block parent.html",{'data':k})



def Viewregisteredparent(request):
    k=Parent.objects.filter(status='pending')
    return render(request,"adminn/View registred parent.html",{'data':k})

def Viewregisteredparent_post(request):
    Search = request.POST['textfield']
    k=Parent.objects.filter(status='pending',name__icontains=Search)
    return render(request,"adminn/View registred parent.html",{'data':k})


def blockparent(request,id):
    Parent.objects.filter(LOGIN_id=id).update(status='blocked')
    Login.objects.filter(id=id).update(type='blocked')
    return HttpResponse('<script>alert("parent blocked ");window.location="/MyApp/Viewblockparent/"</script>')

def unblockparent(request,id):
    Parent.objects.filter(LOGIN_id=id).update(status='pending')
    Login.objects.filter(id=id).update(type='parent')
    return HttpResponse('<script>alert("parent blocked ");window.location="/MyApp/Viewblockparent/"</script>')



# parent

def parent_home(request):
    return render(request,"parent/aindex.html")


def p_signup(request):
    return render(request,"addd.html")

def p_signup_post(request):
    name=request.POST['textfield']
    Dob=request.POST['textfield2']
    Gender=request.POST['gender']
    Place=request.POST['textfield3']
    Post=request.POST['textfield4']
    Pin=request.POST['textfield5']
    District=request.POST['textfield6']
    Email=request.POST['Email']
    phone_no=request.POST['phone_no']
    Password=request.POST['textfield7']
    Confirm_password=request.POST['textfield8']



    lg=Login()
    lg.username=Email
    lg.password=Confirm_password
    lg.type="parent"
    lg.save()

    p=Parent()
    p.name=name
    p.gender=Gender
    p.dob=Dob
    p.email=Email
    p.phoneno=phone_no
    p.place=Place
    p.post=Post
    p.pin=Pin
    p.district=District
    p.status="pending"
    p.LOGIN=lg
    p.save()


    return HttpResponse('<script>alert("Sign Up successfully");window.location="/MyApp/login/"</script>')



def p_change_password(request):
    return render(request,"Parent/Change Password.html")

def p_change_password_post(request):
    old_password=request.POST['oldpwd']
    New_password=request.POST['newpwd']
    confirm_password=request.POST['cfmpwd']
    lid=request.session['lid']
    l=Login.objects.get(id=lid)
    if l.password==old_password:
        if New_password==confirm_password:
            Login.objects.filter(id=lid).update(password=confirm_password)
            return HttpResponse('<script>alert("Password Changed");window.location="/MyApp/login/"</script>')
        else    :
            return HttpResponse('<script>alert("New Password and Confirm Password Mismatch");window.location="/MyApp/p_change_password/"</script>')
    else :
        return HttpResponse('<script>alert("old Password and New Password mismatch");window.location="/MyApp/p_change_password/"</script>')

def p_view_profile(request):
    pp=Parent.objects.get(LOGIN_id=request.session['lid'])
    return render(request, "Parent/view profile.html",{'data':pp})


def p_edit_profile(request):
    pp=Parent.objects.get(LOGIN_id=request.session['lid'])
    return render(request,"Parent/edit profile.html",{'data':pp})


def p_edit_profile_post(request):
    name = request.POST['textfield']
    Dob = request.POST['textfield2']
    Gender = request.POST['radio']
    Place = request.POST['textfield3']
    Post = request.POST['textfield4']
    Pin = request.POST['textfield5']
    District = request.POST['textfield6']
    Email = request.POST['Email']
    phone_no = request.POST['phone_no']


    lg = Login.objects.get(id=request.session['lid'])
    lg.username = Email
    lg.save()

    p = Parent.objects.get(LOGIN_id=request.session['lid'])
    p.name = name
    p.gender = Gender
    p.dob = Dob
    p.email = Email
    p.phoneno = phone_no
    p.place = Place
    p.post = Post
    p.pin = Pin
    p.district = District
    p.save()
    return HttpResponse('<script>alert("updated");window.location="/MyApp/p_view_profile/"</script>')


def p_child_phone_registration(request):
    from datetime import datetime,timedelta
    date=datetime.now().date()
    max_dob = date - timedelta(days=18 * 365)  # Approximately 18 years

    # Format the max date in YYYY-MM-DD format (for use in the HTML input)
    max_dob_str = max_dob.strftime('%Y-%m-%d')

    # Render the form with the max_dob as context
    return render(request, "Parent/child phone registration.html", {"max_dob": max_dob_str})
    # return render(request,"Parent/child phone registration.html")


def p_child_phone_registration_post(request):
    dob=request.POST['textfield4']
    name=request.POST['textfield']
    Phone_no=request.POST['textfield2']
    IMEI_no =request.POST['textfield3']
    cp=Childphoneregistration()
    cp.PARENT=Parent.objects.get(LOGIN_id=request.session['lid'])
    cp.name=name
    cp.phoneno=Phone_no
    cp.imeino=IMEI_no
    cp.dob=dob
    cp.save()
    return HttpResponse('<script>alert("phone registred");window.location="/MyApp/p_child_phone_registration/"</script>')


def p_view_call_logs(request,id):
    request.session["id"]=id
    data=Calllogs.objects.filter(CHILDID_id=id)
    return render(request,"Parent/view calllogs.html",{"data":data})

def p_view_call_logs_post(request):
    fromdate=request.POST['fromd']
    todate=request.POST['tod']
    data = Calllogs.objects.filter(CHILDID_id=request.session['id'],date__range=[fromdate,todate])
    return render(request, "Parent/view calllogs.html", {"data": data})

def p_view_sms_logs(request,id):
    request.session["id"]=id

    data =Sms.objects.filter(CHILDID_id=request.session['id'])
    return render(request,"Parent/Sms Logs.html",{"data":data})

def p_view_sms_logs_post(request):
    fromdate = request.POST['fromd']
    todate = request.POST['tod']
    data = Sms.objects.filter(CHILDID_id=request.session['id'], date__range=[fromdate, todate])
    return render(request, "Parent/Sms Logs.html", {"data": data})


def p_view_contact_logs(request,id):
    request.session["id"] = id
    data = Contactbook.objects.filter(CHILDID_id=request.session['id'])
    return render(request,"Parent/Contact Book.html",{"data":data})

def p_view_contact_logs_post(request):
    fromdate = request.POST['fromd']
    todate = request.POST['tod']
    data = Contactbook.objects.filter(CHILDID_id=request.session['id'], date__range=[fromdate, todate])
    return render(request, "Parent/Contact Book.html", {"data": data})


def p_view_event(request,id):
    request.session["id"]=id
    data = Event.objects.filter(CHILDID_id=request.session['id'])
    return render(request,"Parent/Event.html",{"data":data})

def p_view_event_post(request):
    fromdate = request.POST['fromd']
    todate = request.POST['tod']
    data = Event.objects.filter(CHILDID_id=request.session['id'], date__range=[fromdate, todate])
    return render(request, "Parent/Event.html", {"data": data})

def p_view_phone(request):
    data=Childphoneregistration.objects.filter(PARENT__LOGIN_id=request.session['lid'])
    return render(request,"Parent/view phone.html",{'data':data})

def p_view_phone_post(request):
    phoneno= request.POST['numbr']
    data = Childphoneregistration.objects.filter(PARENT__LOGIN_id=request.session['lid'],phoneno__icontains=phoneno)
    return render(request, "Parent/view phone.html", {'data': data})

def p_view_location_history(request,id):
    data=Location.objects.filter(CHILD_id=id)
    return render(request,"Parent/View location history.html",{'data':data})

def p_view_location_history_post(request):
    return







def p_control_phone(request):
    data = Childphoneregistration.objects.filter(PARENT__LOGIN_id=request.session['lid'])

    dms=Control.objects.filter(CHILDID__PARENT__LOGIN_id= request.session['lid'])
    return render(request,"Parent/control phone.html",{'data':data,'dms':dms})



def p_control_phone_post(request):
    brightness= request.POST['bright']
    ringmode= request.POST['ring']
    phone= request.POST['phone']
    touch = request.POST['touch']

    Control.objects.filter(CHILDID_id=phone).delete()


    data = Control()
    data.touch=touch
    data.brightness=brightness
    data.ringmode=ringmode
    data.CHILDID_id=phone
    data.save()
    return HttpResponse('<script>alert("phone registred");window.location="/MyApp/p_control_phone/"</script>')



def p_send_review(request):
     return render(request,"Parent/send review.html")

def p_send_review_post(request):
    review=request.POST['review']
    rating=request.POST['rating']


    data= Review()
    data.review=review
    data.rating=rating
    data.date= datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data.USERID= Parent.objects.get(LOGIN_id=request.session['lid'])
    data.save()
    return HttpResponse('<script>alert("Thanks fro your review");window.location="/MyApp/p_view_phone/"</script>')







def edit_childphone(request,id):
    res=Childphoneregistration.objects.get(id=id)
    return render(request,'parent/edit childphone.html',{'data':res})


def child_phone_edit_post(request):
    name = request.POST['textfield']
    phone = request.POST['textfield2']
    imei = request.POST['textfield3']
    dob = request.POST['textfield4']
    id = request.POST['id']
    cobj = Childphoneregistration.objects.get(id=id)
    cobj.name = name
    cobj.phoneno = phone
    cobj.imeino=imei
    cobj.dob=dob
    cobj.PARENT=Parent.objects.get(LOGIN=request.session['lid'])
    cobj.save()
    return HttpResponse('''<script>alert('success');window.location="/MyApp/p_view_phone/"</script>''')


def delete_child_phone(request,id):
    cobj = Childphoneregistration.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted');window.location="/MyApp/p_view_phone/"</script>''')









def addzone(request,id):
    if request.session['lid'] != "":
        pobj = Childphoneregistration.objects.get(id=id)
        return render(request, 'parent/zone control.html', {"data": pobj})
    else:
        return HttpResponse('''<script>alert("You Are Logged Out...");window.location='/MyApp/login/'</script>''')

def addzone_post(request):
    zonename = request.POST['zonen']
    date = request.POST['date']
    fromtime= request.POST['fromtime']
    totime= request.POST['totime']
    day= request.POST['day']
    pid=request.POST['pid']

    pobj=Zone()
    pobj.place=zonename
    pobj.status='pending'
    pobj.CHILDID_id=pid
    pobj.day=day
    pobj.fromtime=fromtime
    pobj.totime=totime
    pobj.date=date
    pobj.save()
    return HttpResponse('''<script>alert("added");window.location="/MyApp/p_view_phone/"</script>''')

def viewzone(request,id):
    if request.session['lid'] != "":
        zobj = Zone.objects.filter(CHILDID_id=id)
        return render(request, 'parent/viewzone.html', {"data": zobj})
    else:
        return HttpResponse('''<script>alert("You Are Logged Out...");window.location='/MyApp/login/'</script>''')

def zonesearch(request):
    if request.session['lid'] != "":
        search = request.POST['search']
        zobj = Zone.objects.filter(place__contains=search)
    else:
        return HttpResponse('''<script>alert("You Are Logged Out...");window.location='/MyApp/login/'</script>''')

    return render(request,'parent/viewzone.html',{"data":zobj})

def editzone(request,id):
    if request.session['lid'] != "":
        zobj = Zone.objects.get(id=id)
        return render(request, 'parent/editzone.html', {"data": zobj})
    else:
        return HttpResponse('''<script>alert("You Are Logged Out...");window.location='/MyApp/login/'</script>''')



def editzone_post(request):
    zonename = request.POST['zonen']
    date = request.POST['date']
    fromtime = request.POST['fromtime']
    totime = request.POST['totime']
    day = request.POST['day']
    zid=request.POST['zid']

    pobj=Zone.objects.get(id=zid)
    pobj.place = zonename
    pobj.status = 'pending'
    pobj.day = day
    pobj.fromtime = fromtime
    pobj.totime = totime
    pobj.date = date
    pobj.save()
    return HttpResponse('''<script>alert("Updated");window.location="/MyApp/view_child_phone/"</script>''')



def deletezone(request,id):
    res=Zone.objects.get(id=id).delete()
    return HttpResponse('''<script>alert("Deleted");window.location="/MyApp/view_child_phone/"</script>''')



def default_zoneset(request,id):
    zobj=Zone.objects.get(id=id)
    zobj.status='default'
    zobj.save()
    return HttpResponse('''<script>alert("Default seted");window.location="/MyApp/parenthome/"</script>''')





###################################



def and_insertcall(request):
    phone_id=request.POST['phone_id']
    phone_number=request.POST['phone_number']
    call_duration=request.POST['call_duration']
    type=request.POST['type']

    import datetime
    d=datetime.datetime.now().date()
    t=datetime.datetime.now().time()

    pobj=Childphoneregistration.objects.get(imeino=phone_id)

    cobj=Calllogs()
    cobj.CHILDID_id=pobj.id
    cobj.fromto=phone_number
    # cobj.duration=call_duration
    cobj.type=type
    cobj.date=d
    cobj.time=t
    cobj.save()
    return JsonResponse({"status":'ok'})
def and_insertmessage(request):
    message = request.POST['message']
    number = request.POST['phone_id']
    type = request.POST['type']
    imei = request.POST['imei']

    import datetime
    d=datetime.datetime.now().date()
    t=datetime.datetime.now().time()

    pobj=Childphoneregistration.objects.get(imeino=imei)

    sobj=Sms()
    sobj.CHILDID_id=pobj.id
    sobj.from_to=number
    sobj.sms=message
    sobj.type=type
    sobj.date=d
    sobj.time=t
    sobj.save()
    return JsonResponse({"status":'ok'})

from django.http import JsonResponse
from django.utils.timezone import now  # Use timezone-aware datetime
import datetime

def and_insertlocation(request):
    # Retrieve POST data
    latitude = request.POST.get('lati')
    longitude = request.POST.get('longi')
    place = request.POST.get('location')
    phone_id = request.POST.get('imei')

    print(phone_id,"heeeeyyyyyyyyyyyyyyyyyyyy")


    current_datetime = now()
    current_date = current_datetime.date()
    current_time = current_datetime.time()
    print(current_time,'llll')
    child_phone=Childphoneregistration.objects.get(imeino=phone_id).id
    Location.objects.create(
        CHILD=Childphoneregistration.objects.get(imeino=phone_id),
        logtitude=longitude,
        latitude=latitude,
        place=place,
        date=current_date
    )

    zone1 = Zone.objects.filter(CHILDID__imeino=child_phone).exists()
    if zone1:
        zone = Zone.objects.get(CHILDID__imeino=child_phone)[0]

        if (zone.place != place and zone.date == current_date and zone.fromtime <= current_time <= zone.totime):
            zone.place = place
            zone.status = 'zone changed'
            zone.date = current_date
            zone.save()


        obj=Zoneclient()
        obj.date=current_date
        obj.time=current_time
        obj.place=place
        obj.ZONE=zone
        obj.CHILDID_id=child_phone
        obj.save()

    return JsonResponse({"status": "ok"})





def and_profile(request):
    imei = request.POST.get('imei')

    phone = Childphoneregistration.objects.get(imeino=imei).id
    profile = Control.objects.filter(CHILDID_id=phone)

    if profile.exists():
        profile= profile[0]
        return JsonResponse({
            "status": "ok",
            "touch": profile.touch,
            "mode": profile.ringmode,
            "brightness": profile.brightness
        })
    else:
        return JsonResponse({"status": "no"})

def and_insertcontact(request):
    imei = request.POST['imei']
    phno = request.POST['phone_no']
    pobj = Childphoneregistration.objects.get(imeino=imei)
    print(pobj.id)
    import json
    qq = json.loads(phno)
    for i in qq:
        # print(i)
        # print(i["displayName"])
        if i["contactNumbers"] != "":
            try:
                cobj=Contactbook.objects.filter(CHILDID_id=pobj.id,phoneno=i["contactNumbers"])
                if len(cobj) == 0:
                    cbj=Contactbook()
                    cbj.CHILDID_id=pobj.id
                    cbj.name=i["displayName"]
                    cbj.phoneno=i["contactNumbers"]
                    cbj.date=datetime.datetime.now()
                    cbj.save()
            except Exception as e:
                print(e)
    return JsonResponse({"status":"ok"})




























######################################


def and_calenderevents(request):
    PHONEID=request.POST['phone_id']

    print(PHONEID)
    phonenumber=request.POST['number']
    data=json.loads(phonenumber)



    print(data)
    for i in data:


        # print(i['time'],"heeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee")

        # a=datetime.datetime.fromtimestamp(float(i['time']))
        # print("hihiihiiiiihiiiih",a)\

        if Event.objects.filter(event= i['title']).exists():
            pass
        else:
            obj = Event()
            obj.CHILDID = Childphoneregistration.objects.get(imeino=PHONEID)
            obj.event = i['title']
            obj.date=i['time']
            print(i['time'],'llllllllllllllll')
            obj.save()
    return JsonResponse({'status':'ok'})