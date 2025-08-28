from flask import Flask,render_template,redirect,request,flash,url_for,jsonify,Response,make_response
from .DB import ServicePersonalUpdate,ServiceAccountDelete,ServiceItemDelete,CatDelete,DeleteServicePro,OrderActionChange,AddressDataOrder,GetDataOrder,OrderInsert,priceFilter,ClientIdReturn,ServiceProIdReturn,AddressDelete,AddressData,AddressInsert,ClientDetailsData,ClientdetailsUpdate,SessionDb,ClientAllData,ClientLoginDataGet,ClientcreateAccount,GetServiceProDetailsClient,UpdateServiceProStatus,CatName,ServiceName,insertServiceTable,GetCategoryData,AddCategory,GetServiceDate,GetServiceProDetails,InsertServiceProfAccount,GetIdServiceCat,GetIdServiceItem,ServiceProLoginData
from datetime import date,datetime,timedelta,timezone
from jwt import encode,decode,ExpiredSignatureError
from werkzeug.utils import secure_filename
from bcrypt import gensalt,hashpw,checkpw
from sqlalchemy import text
from flask_cors import CORS
from os import path,listdir
from json import load
from .RedisConfig import SetCart,GetCartData,InsertCart,DeleteCart
from flask_mail import Mail
from .Celery.celery_config import celery_init_app
from .Celery.Task import GETCSVFILE
from celery.schedules import crontab
from .SMPTMAIL import SendMailSMTP
from jinja2 import Template
from time import sleep




UPLOAD_SERVICE_IMAGE_PATH = "./Controllers/static/DBIMAGES/serviceimages"
UPLOAD_CATEGORY_IMAGE_PATH = "./Controllers/static/DBIMAGES/categoryimages"



app = Flask(__name__)
cors = CORS(app)
DB = SessionDb()





app.config["UPLOAD_SERVICE_IMAGE_PATH"] = UPLOAD_SERVICE_IMAGE_PATH
app.config["UPLOAD_CATEGORY_IMAGE_PATH"] = UPLOAD_CATEGORY_IMAGE_PATH
app.config["LOGIN_STATUS"] = open('./Store/token.txt','+r').readline()
app.config["API_KEY"] = "householdservice11062000";


app.config['MAIL_SERVER']='smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USERNAME'] = 'hhmservice6@gmail.com'
app.config['MAIL_PASSWORD'] = 'aarthi11062000'
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True

app.config.from_mapping(
    CELERY=dict(
        broker_url="redis://localhost:6379",
        result_backend="redis://localhost:6379",
        task_ignore_result=True,
    )
)

ALOGRITHM="HS256"
KEY = "hhmservice"
PORT = 5000
mailsent = Mail(app=app)



# CELERY INIT \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\----------------------------------\

celery_init_app(app=app)

celery_app = app.extensions["celery"]


@celery_app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):

    # daily reminders for service professionals
    sender.add_periodic_task(crontab(hour=18,minute=30), Scheduled_job_daily_reminders.s(),name="daily scheduled")

    #monthly report for client through emails
    sender.add_periodic_task(crontab(0,0,day_of_month=1), Scheduled_job_daily_reminders.s())


@celery_app.task
def Scheduled_job_daily_reminders():
    servicePro = GetServiceProDetailsClient(db=DB,action="admin")
    orders = GetDataOrder(db=DB,action="admin")
    filterDataPending = []
    for sp in servicePro:
        for ord in orders:
            if sp.id == ord.sp_id:
                if ord.order_status == "requested" or ord.order_status == "assigned":
                    filterDataPending.append(sp.sp_email)

    if len(filterDataPending) > 0:
        msgFormatt = """
        <div>
            <h1>
                HHMSERVICE Warning:-
                <br>
                <br>
            </h1>
            <p>You have pending works please complete that before customer cancel or</p>
            <p>You have a Service request from custumers</p>
        </div>

        """

        print(filterDataPending)
        for i in filterDataPending:
            SendMailSMTP(clientmail=i,sub="HHMSERVICE Warning",msgs=msgFormatt)
        
        print("done")

@celery_app.task
def Scheduled_job_Monthly_activity():
    clientdata = ClientAllData(db=DB)["logindetails"]
    orders = GetDataOrder(db=DB,action="admin")

    for cd in clientdata:
        filterData = []
        for ord in orders:
            if ord.client_id == cd.id:
                filterData.append(ord)
        word = Template("""
        <div>
            <h1>Monthly Activity Report</h1>
            <table style="border:1px solid black;border-collapse: collapse;">

                <thead>
                    <tr style="border:1px solid black;">
                        <th style="border:1px solid black;">Service Name</th>
                        <th style="border:1px solid black;">Service Status</th>
                        <th style="border:1px solid black;">Service Date</th>
                    </tr>
                </thead>
                <tbody>
                    {% for i in filterData %}
                        <tr>
                            <td style="border:1px solid black;">
                                {{ServiceName(db=DB,id=i.sp_id)}}
                            </td>
                            <td style="border:1px solid black;">
                                {{i.order_status}}
                            </td>
                            <td style="border:1px solid black;">
                                {{i.order_date}}
                            </td>
                        </tr>
                    {% endfor %}

                </tbody>
            </table>
            
        </div>
        """).render({"filterData":filterData,"ServiceName":ServiceName,"DB":DB})

        SendMailSMTP(clientmail=cd.username,sub="Monthly Activity Report",msgs=word)

    print("Done")


########################################################\\\\\\\








def CityStateDataJSON():
    file = open('./Controllers/data.json','r')
    data = load(file)
    return data

def CheckJWT(token):
    Check = decode(token,KEY,ALOGRITHM)
    return Check

def DateReturn():
    return datetime.now()

def setterToken(time):
    try:
        pay = encode({"exp":datetime.now(tz=timezone.utc) + timedelta(seconds=time)},KEY,ALOGRITHM)
        file = open('./Store/token.txt','+w')
        file.write(pay)
        file.close()
        app.config["LOGIN_STATUS"] = pay
        return "success"
    except Exception as err:
        print(err)
        return "error"
    
def ExtensionSplitter(filename):
    extenfile = ['png','jpg','jpeg','webp']
    filesplit = filename.split(".")[1]
    if filesplit in extenfile:
        return filesplit
    return None

def Catdic(data):
    final = dict()
    for i in data:
        final[i.category_name] = []
    return final

def singleName(name):
    data = name.split(" ")
    if len(data) > 1:
        names = ""
        for i in data:
            names+=i
        return names
    else:
        return name
    
def AppAssetdata(catData,serviceData):
    imagesNamecon = listdir("./Controllers/static/DBIMAGES/serviceimages")
    categoryImage = listdir("./Controllers/static/DBIMAGES/categoryimages")
    servicedata = []
    categorydata = []
    for ser in serviceData:
        # print(ser.s_imgpath)
        for id in catData:
            if id.id == ser.s_catid:
                obj = {"id":"","img":"","name":"","cat":""}
                obj["id"] = ser.id
                obj["name"] = ser.s_name
                obj["cat"] = id.category_name
                for filename in imagesNamecon:
                    if singleName(ser.s_name) == filename.split(".")[0]:
                        obj["img"] = "http://localhost:5000/static/DBIMAGES/serviceimages/"+filename
                servicedata.append(obj)

    for item in catData:
        for imagesrc in categoryImage:
            if singleName(item.category_name) == imagesrc.split(".")[0]:
                obj1 = {"id":"","name":"","img":""}
                obj1["id"] = item.id
                obj1["name"] = item.category_name
                obj1["img"] = "http://localhost:5000/static/DBIMAGES/categoryimages/"+imagesrc
                categorydata.append(obj1)

    final = {"category":categorydata,"servicedata":servicedata}
    return final

def ObjectToList(data):
    final = []
    for cat in data:
        obj = {"id":cat.id,"item":cat.category_name}
        final.append(obj)
    return final

def GenratePassword(password):
    salt = gensalt(rounds=12)
    hashpass = hashpw(password=password,salt=salt)
    return hashpass

def checkpassword(currentpass,hashcode):
    checkFlag = checkpw(password=currentpass,hashed_password=hashcode)
    return checkFlag

def loginverifying(user,passw):
    sql = text(f'select id,username,password from admintable where username = "{user}"')
    userlogindata = DB.execute(sql).fetchall()
    if userlogindata != []:
        passworddb = userlogindata[0][2]
        covert =passw.encode('utf-8')
        if checkpassword(covert,passworddb):
            return {"status":"success"}
        else:
            return {"status":"invalid password"}
    else:
        return {"status":"invalid username"}
         
def imgSplitter(src):
    srcsplit = src.split("static")[1]
    filename = srcsplit.split("\*")
    src = filename[0]
    return src

def setserviceData(serdata,catdata):
    finalDataInterface = Catdic(catdata)
    for ser in serdata:
        # print(ser.s_imgpath)
        for id in catdata:
            if id.id == ser.s_catid:
                obj = {"id":"","img":"","name":"","date":""}
                obj["id"] = ser.id
                obj["img"] = imgSplitter(ser.s_imgpath)
                obj["name"] = ser.s_name
                obj["date"] = ser.s_createdate
                finalDataInterface[id.category_name].append(obj)
    return finalDataInterface

def ClassObjToDict(type,data):
    finaldata = []
    if type == "spd":
        if len(data) > 0:
            for j in data:
                interfacecol = ["id",
                                "sp_name"
                                ,"sp_email"
                                ,"sp_mobile" ,"sp_address" ,"sp_servicecat","sp_serviceitem","sp_exper" ,"sp_price" ,"sp_locstate" ,"sp_loccity" ,"sp_Status" ] 
                mainobj = dict()
                for i in interfacecol:
                    mainobj[i] = None

                mainobj["id"] = j.id
                mainobj["sp_name"] = j.sp_name
                mainobj["sp_email"] = j.sp_email
                mainobj["sp_mobile"] = j.sp_mobile
                mainobj["sp_address"] = j.sp_address
                mainobj["sp_servicecat"] = CatName(db=DB,id=j.sp_servicecat) 
                mainobj["sp_serviceitem"] =ServiceName(db=DB,id=j.sp_serviceitem) 
                mainobj["sp_exper"] = j.sp_exper
                mainobj["sp_price"] = j.sp_price
                mainobj["sp_locstate"] = j.sp_locstate
                mainobj["sp_loccity"] = j.sp_loccity
                mainobj["sp_Status"] = j.sp_Status

                finaldata.append(mainobj)
            return finaldata
        else:
            return []
    
    
    elif type == "spd_client":
        if len(data) > 0:
            for j in data:
                interfacecol = ["id",
                                "sp_name"
                                ,"sp_email"
                                ,"sp_mobile","sp_servicecat","sp_serviceitem","sp_exper" ,"sp_price" ] 
                mainobj = dict()
                for i in interfacecol:
                    mainobj[i] = None

                mainobj["id"] = j.id
                mainobj["sp_name"] = j.sp_name
                mainobj["sp_email"] = j.sp_email
                mainobj["sp_mobile"] = j.sp_mobile
                mainobj["sp_servicecat"] = CatName(db=DB,id=j.sp_servicecat) 
                mainobj["sp_serviceitem"] = ServiceName(db=DB,id=int(j.sp_serviceitem)) 
                mainobj["sp_exper"] = j.sp_exper
                mainobj["sp_price"] = j.sp_price

                finaldata.append(mainobj)
            return finaldata
        else:
            return []
    
    elif type == "Address_client":
        for j in data:
            interfacecol = ["id","cname","cdn","cs","cc","cl","cid","cm","cloc"]
            mainobj = dict()
            for i in interfacecol:
                mainobj[i] = None

            mainobj["id"] = j.id
            mainobj["cname"] = j.c_name
            mainobj["cdn"] = j.c_DoorNo
            mainobj["cs"] = j.c_Street
            mainobj["cc"] = j.c_City
            mainobj["cl"] = j.c_landmark
            mainobj["cm"] = j.c_mobile
            mainobj["cid"] = j.c_id
            mainobj["cloc"] = j.c_location

            finaldata.append(mainobj)
        
        return finaldata

    elif type == "orderclient":
        for j in data:
            interfacecol = ["oid","cid","spid","addid","os","od","ocd","r","sprr","spp","spr"]
            mainobj = dict()


            for i in interfacecol:
                mainobj[i] = None

            sp= GetServiceProDetailsClient(db=DB,action="order",id=j.sp_id)[0]
            Address = AddressDataOrder(db=DB,id=j.address_id)[0]

            


            mainobj["oid"] = j.order_id
            mainobj["cid"] = j.client_id
            mainobj["spid"] = {"spmail":sp.sp_email,"spname":sp.sp_name,"spmobile":sp.sp_mobile,"service":ServiceName(db=DB,id=sp.sp_serviceitem)}
            mainobj["addid"] = {"addid":Address.id,"clientname":Address.c_name,
                                "door":Address.c_DoorNo,"str":Address.c_Street,
                                "city":Address.c_City,'land':Address.c_landmark,
                                "mobile":Address.c_mobile,"loc":Address.c_location}
            mainobj["os"] = j.order_status
            mainobj["od"] = j.order_date
            mainobj["ocd"] = j.order_comp_date
            mainobj["r"] = j.review
            mainobj["sprr"] = j.sp_reply
            mainobj["spp"] = j.sp_price
            mainobj["spr"]= j.sp_rating

            finaldata.append(mainobj)
        

        return finaldata


def CSVCOVERTED(id):
    try:
        servdata = GetDataOrder(db=DB,action="servicepro",mail=id)
        finalData = []
        if len(servdata) > 0:
            for i in servdata:
                if i.order_status == "completed":
                    obj = {"Service_id":i.sp_id,"Customer_id":i.client_id,"Proessional_id":i.client_id,"Date_of_request":str(i.order_date),"Review":i.review}
                    finalData.append(obj)
        
        if len(finalData) > 0:
            return finalData
        else:
            return None

    except Exception as err:
        print(err)
        return None












# client http route and data fetching 

@app.route("/service/download/<string:mail>")
def downloadfile(mail):
    data = CSVCOVERTED(id=mail)
    if data is not None:
        file = GETCSVFILE.delay(data)
        sleep(3)
        return {"status":"good","excellink":"http://localhost:5000/static/Excel/data.xlsx"}

    else:
        return {"status":"bad","excellink":"none"}




@app.route("/servicedata/<string:key>/all")
def AllServiceData(key):
    try:
        if key == app.config.get("API_KEY"):
            listCategory = GetCategoryData(DB)
            listService = GetServiceDate(DB)
            fulldata = AppAssetdata(listCategory,listService)
            final = jsonify(fulldata)
            return final
        return "invalid"
    except Exception as err:
        print(err)

@app.route("/locations")
def LocationApi():
    data = CityStateDataJSON()
    return jsonify(data)

@app.route("/servicepro/<string:action>/<int:id>/<string:city>")
def ServiceProdata(action,id,city):
    if action == "all":
        DBData = GetServiceProDetailsClient(db=DB,action=action,id=id,city=city)
        data = ClassObjToDict(type="spd_client",data=DBData)
        return data
    return []

@app.route("/client/createaccount",methods=["POST","GET"])
def ClientCreateAccount():
    try:
        if request.method == "POST":
            clientdata = request.json
            hashpass = GenratePassword(clientdata["password"].encode()).decode('utf-8')
            email = clientdata["email"]
            insertres = ClientcreateAccount(db=DB,email=email,password=hashpass)
            if insertres == "email found":
                return {"status":"account found"}
            
            SetCart(email)
            return {"status":"account created"}
        return {"status":"server problem"}    

    except:
        return {"status":"error"}

@app.route("/client/login",methods=["POST","GET"])
def ClientLogin():
    try:
        if request.method == "POST":
            clientdata = request.json
            email = clientdata["email"]
            userdata = ClientLoginDataGet(db=DB,email=email)
            if len(userdata) > 0:
                password = userdata[0].password
                passwordCheck = checkpassword(clientdata["password"].encode(),password.encode())
                if passwordCheck:
                    logintoken = encode({"exp":datetime.now(tz=timezone.utc) + timedelta(seconds=3600)},KEY,ALOGRITHM)
                    userresdata = {"token":logintoken,"user":email}
                    # res = make_response("hello")
                    # res.headers['Content-Type'] = 'text/plain'
                    # res.set_cookie("HHMCLIENTTOKEN",logintoken,)
                    return {"status":"success","data":userresdata}
                    # return userresdata
                return {"status":"invalid credentials"}
            return {"status":"invalid credentials"}
    except Exception as err:
        print(err)
        return "err"

@app.route("/client/loginstatus/<string:token>/<string:userid>")
def ClientLoginStatus(token,userid):
    try:
        tokenres = CheckJWT(token=token)
        if tokenres:
            return {"status":"valid"}
        return {"status":"expired"}
    except Exception as err:
        return {"status":"expired"}

@app.route("/cartdata/<string:id>")
def ClientCartData(id):
    try:
        data = GetCartData(id=id)
        if data["rediscart"] == None:
            return {"status":"good","err":None,"rediscart":[]}
        else:
            return data
    except Exception as err:
        print(err)
        return "err"
    
@app.route("/client/cart/<string:actiontype>/<string:id>",methods=["POST","GET"])
def ClientCartAction(actiontype,id):
    try:
        if actiontype == "add":
            cartdata = request.json
            IC = InsertCart(id,cartdata)
            if IC == "inserted":
                return {"status":"inserted"}
            else:
                return {"status":"not inserted"}
        elif actiontype == "delete":
            cartItem = request.json
            DC = DeleteCart(id,cartItem["index"])
            return {"status":"deleted"}
    except Exception as err:
        print(err)
        return "err"

@app.route("/clientdetails/update/<string:action>",methods=["POST","GET"])
def ClientEdit(action):
    try:
        if action == "name-gender":
            clientsidedata = request.json
            clientupdate = ClientdetailsUpdate(
                db=DB,
                action=action,
                id=clientsidedata.get("userid"),
                name=clientsidedata.get("name"),
                gender=clientsidedata.get("gender")
                )
            return clientupdate
        elif action == "mobile":
            clientsidedata = request.json
            clientupdate = ClientdetailsUpdate(
                db=DB,
                action=action,
                id=clientsidedata.get("userid"),
                mobile=clientsidedata.get("mobile")
                )
            return clientupdate
    except Exception as err:
        print(err)
        return "err"
    
@app.route("/clientdetails/<string:mail>")
def ClientdetailsGet(mail):
    try:
        data = ClientDetailsData(db=DB,id=mail)
        obj = {"id":data[0].id,"name":data[0].Name,"mobile":data[0].Mobile,"gen":data[0].Gender}
        return obj
    except Exception as err:
        print(err)
        return "err"


@app.route("/client/address/<string:action>",methods=["POST","GET"])
def clientAddressAction(action):
    try:
        if action == "add":
            cad = request.json
            add_address = AddressInsert(db=DB,clientid=cad["mail"],name=cad["name"],mobile=cad["mobile"],doorno=cad["dn"],street=cad["street"],city=cad["city"],landmark=cad["lm"],location=cad["loc"])
            if add_address == "success":
                return "success"
            else:
                return "not success"
        elif action == "del":
            cad = request.json
            res = AddressDelete(db=DB,id=cad["id"])
            return res 

    except Exception as err:
        print(err)
        return "err"



@app.route("/clientaddress/<string:mail>")
def ClientAddressData(mail):
    data = AddressData(db=DB,mail=mail)
    obj = {"add":ClassObjToDict(type="Address_client",data=data)}
    return obj

@app.route("/check/client")
def checkcli():
    res = make_response("hello")
    res.headers['Content-Type'] = 'text/plain'
    res.set_cookie("hello","dfhdsfgdsfdsgfh",expires=2)
    return res


@app.route("/client/orderconfirm/<string:mail>",methods=["POST","GET"])
def OrderConfrim(mail):
    try:
        data = request.json
        print(data)
        for i in data["ser"]:
            serviceID = ServiceProIdReturn(db=DB,mail=i[0])
            clientID = ClientIdReturn(db=DB,mail=mail)
            AddressID = int(data["add"])
            price = priceFilter(db=DB,mail=i[0])
            dateO = DateReturn()
            order = OrderInsert(db=DB,cID=clientID,serID=serviceID,addID=AddressID,Price=price,DOR=dateO)
            DeleteCart(mail,0)
        return "order inserted"
    except Exception as err:
        print(err)
        return "err"

@app.route("/client/orderlist/<string:mail>")
def OrderDataClient(mail):
    try:
        print(mail)
        orderdata = GetDataOrder(db=DB,action="client",mail=mail)
        orderobj = {"orderdata":ClassObjToDict(type="orderclient",data=orderdata)}
        return orderobj
    except Exception as err:
        print(err)
        return "err"


#Service professional account creating and login etc

@app.route("/service/order/<string:action>/<int:id>")
def OrderAction(action,id):
    res= OrderActionChange(db=DB,action=action,id=id)
    if res is not None:
        return "updated"
    return "not updated"



@app.route("/order/review/<int:orderid>",methods=["POST","GET"])
def OrderReview(orderid):
    try:
        if request.method == "POST":
            reviewdata = request.json
            res = OrderActionChange(db=DB,action='reply submit',id=orderid,review=reviewdata)
            return res
    except Exception as err:
        print(err)
        return "err"

@app.route("/order/client/review/<int:orderid>",methods=["POST","GET"])
def OrderReviewClient(orderid):
    try:
        if request.method == "POST":
            reviewdata = request.json
            res = OrderActionChange(db=DB,action='review submit',id=orderid,review=reviewdata)
            return res
    except Exception as err:
        print(err)
        return "err"

@app.route("/servicepro/createaccount/",methods=["POST","GET"])
def ServiceProfAccount():
    try:
        if request.method == "POST":
            serviceData = request.json
            hashpass = GenratePassword(serviceData["password"].encode())
            ServicecategoryId = GetIdServiceCat(db=DB,value=serviceData["serviceCat"]);
            ServiceItemId = GetIdServiceItem(db=DB,value=serviceData["serviceItem"])
            if (ServicecategoryId is not None and ServiceItemId is not None):
                insertres = InsertServiceProfAccount(db=DB,
                                                     name=serviceData["name"],
                                                     email=serviceData["email"],
                                                     mobile=serviceData["mobile"],
                                                     exper=serviceData["exper(year)"],
                                                     price=serviceData["price"],
                                                     address=serviceData["address"],
                                                     state=serviceData["state"],
                                                     city=serviceData["city"],
                                                     password=hashpass.decode(),
                                                     serviceCat=int(ServicecategoryId.id),
                                                     serviceItem=int(ServiceItemId.id))
                if insertres.get("res") == "inserted serviceprof":
                    
                    return {"status":"inserted"}
                return {"status":"not inserted"}
            return {"status":"err in SCI or SCII"}
        return {"status":"err in http verb"}
    
    except Exception as err:
        print(err)
        return "err"


@app.route("/servicepro/login/",methods=["POST","GET"])
def ServiceProfLogin():
    try:
        if request.method == "POST":
            email = request.json["email"]
            password = request.json["password"]
            if email and password:
                SPLD = ServiceProLoginData(db=DB,email=email)
                if SPLD is not None:
                    passresponse = checkpassword(password.encode('utf-8'),SPLD.sp_password.encode('utf-8'))
                    print(passresponse)
                    if passresponse:
                        ServiceProToken = encode({"exp":datetime.now(tz=timezone.utc) + timedelta(seconds=3600)},KEY,ALOGRITHM)
                        userData = {"name":SPLD.sp_name,
                                    "email":SPLD.sp_email,
                                    "status":SPLD.sp_Status,
                                    "servicecat":SPLD.sp_servicecat,
                                    "serviceitem":SPLD.sp_serviceitem,
                                    "state":SPLD.sp_locstate,
                                    "city":SPLD.sp_loccity,
                                    "expreprice":[SPLD.sp_exper,SPLD.sp_price],
                                    "id":SPLD.id,
                                    "address":SPLD.sp_address
                                    }
                        return {"status":"good","token":ServiceProToken,"userdata":userData}
                    else:
                        return {"status":"invaild cerintails"}
                else:
                    return {"status":"invaild cerintails"}
            return {"status":"invaild cerintails"}
    except Exception as err:
        print(err)
        return f'{err}'

@app.route("/servicepro/status/<string:token>/<string:userid>")
def SeriveProStatusCheck(token,userid):
    try:
        if token and userid:
            if CheckJWT(token):
                # SPLD = ServiceProLoginData(db=DB,email=userid)
                # if SPLD is not None:  
                #     userData = {"name":SPLD.sp_name,
                #         "email":SPLD.sp_email,
                #         "status":SPLD.sp_Status,
                #         "servicecat":CatName(db=DB,id=SPLD.sp_servicecat),
                #         "serviceitem":ServiceName(db=DB,id=SPLD.sp_serviceitem),
                #         "state":SPLD.sp_locstate,
                #         "city":SPLD.sp_loccity,
                #         "expreprice":[SPLD.sp_exper,SPLD.sp_price],
                #         "id":SPLD.id,
                #         "address":SPLD.sp_address
                #         }
                return {"status":"valid"}   
            else:
                return {"status":"invalid"}
        else:
            return {"status":"invalid"}
    except Exception as err:
        print(err)
        return {"status":"invalid"}


@app.route("/servicepro/userdetails/<string:mail>")
def Serviceprodetails(mail):
    SPLD = ServiceProLoginData(db=DB,email=mail)
    orderData = GetDataOrder(db=DB,action="servicepro",mail=mail)
    print(orderData)
    if SPLD is not None:  
        userData = {
            "name":SPLD.sp_name,
            "email":SPLD.sp_email,
            "status":SPLD.sp_Status,
            "servicecat":CatName(db=DB,id=SPLD.sp_servicecat),
            "serviceitem":ServiceName(db=DB,id=SPLD.sp_serviceitem),
            "state":SPLD.sp_locstate,
            "city":SPLD.sp_loccity,
            "expreprice":[SPLD.sp_exper,SPLD.sp_price],
            "id":SPLD.id,
            "address":SPLD.sp_address,
            "price":SPLD.sp_price,
            "mobile":SPLD.sp_mobile
            }
        
        userOrderData = []
        for i in orderData:
            Address = AddressDataOrder(db=DB,id=i.address_id)[0]
            mainobj = {}
            mainobj["oid"] = i.order_id
            mainobj["addid"] = {"addid":Address.id,"clientname":Address.c_name,
                                "door":Address.c_DoorNo,"str":Address.c_Street,
                                "city":Address.c_City,'land':Address.c_landmark,
                                "mobile":Address.c_mobile,"loc":Address.c_location}
            mainobj["os"] = i.order_status
            mainobj["od"] = i.order_date
            mainobj["ocd"] = i.order_comp_date
            mainobj["r"] = i.review
            mainobj["sprr"] = i.sp_reply
            mainobj["spp"] = i.sp_price
            mainobj["spr"]= i.sp_rating

            userOrderData.append(mainobj)
            print(mainobj)
        return {"userdata":userData,"orderdata":userOrderData}


@app.route("/service/personal/edit/<int:id>",methods=["POST","GET"])
def serviceprosonalupdate(id):
    try:
        userData = request.json

        update = ServicePersonalUpdate(db=DB,id=id,data=userData)
        if update == "done":
            return {"status":"success"}
        else:
            return {"status":"err"}
    except Exception as err:
        print(err)
        return {"status":"err"}














#....................................................


@app.route('/login')
def Index(Error=None):
    return render_template('login.html',Error=Error)





@app.route('/admin/dashboard')
def Admindash():
    try:
        if app.config.get("LOGIN_STATUS") is not None:
            tokenDecode = CheckJWT(app.config.get("LOGIN_STATUS"))
            if tokenDecode:
                listCategory = GetCategoryData(DB)
                listService = GetServiceDate(DB)
                finaldata = setserviceData(listService,listCategory)
                
                return render_template('dash.html',
                                    date=date.today(),
                                    listCategory=listCategory,
                                    listService=listService,
                                    finaldata = finaldata)
            else:
                return redirect("/login")
        else:
            return redirect('/login')
    except ExpiredSignatureError as JWTERR:
        if JWTERR == "Signature has expired":
            return redirect('/login')
        else:
            return redirect('/login')

@app.route("/")
def IndexRoute():
    try:
        if app.config.get("LOGIN_STATUS") is not None:
            checkstatus = CheckJWT(app.config.get("LOGIN_STATUS"))
            if checkstatus:
                return redirect('/admin/dashboard')
            else:
                return redirect('/login')
        else:
            return redirect('/login')
    except Exception as err:
        if ExpiredSignatureError == "Signature has expired":
            return redirect('/login')
        else:
            return redirect('/login')
    
@app.route("/admin/cat/delete/<int:id>")
def CatDeleted(id):
    res = CatDelete(id=id,db=DB)
    if res == "deleted success":
        return redirect("/admin/dashboard")
    return redirect("/admin/dashboard")

@app.route("/admin/delete/item/<int:id>")
def ItemDeleted(id):
    res = ServiceItemDelete(id=id,db=DB)
    if res == "delete success":
        return redirect("/admin/dashboard")
    return redirect("/admin/dashboard")
    
@app.route('/admin/addservice')
def addservice():
    try:
        if app.config.get("LOGIN_STATUS") is not None:
            tokendecode = CheckJWT(app.config.get("LOGIN_STATUS"))
            if tokendecode:
                listCategory = GetCategoryData(DB)
                return render_template("adds.html",listdata=listCategory)
        else:
            return redirect("/login")
    except ExpiredSignatureError as JWTERR:
        if JWTERR == "Signature has expired":
            return redirect('/login')

@app.route("/admin/verifysp")
def AdminVerify():
    try:
        if app.config.get("LOGIN_STATUS") is not None:
            tokenDecode = CheckJWT(app.config.get("LOGIN_STATUS"))
            if tokenDecode:
                serviceprodata = ClassObjToDict("spd",GetServiceProDetails(db=DB))
                return render_template('verify.html',verdata=serviceprodata)
            else:
                return redirect('/login')
        else:
            return redirect('/login')
    except ExpiredSignatureError as JWTERR:
        if JWTERR == "Signature has expired":
            return redirect('/login')
        else:
            return redirect('/login')

@app.route("/admin/verify/spd/<int:id>")
def VerifySPD(id):
    try:
        value_Status = "VERIFIED"
        SPDUPDATE_RES = UpdateServiceProStatus(value=value_Status,id=id,db=DB)
        if SPDUPDATE_RES == "success updated":
            return redirect('/admin/verifysp')
        return redirect('/admin/verifysp')    
    except Exception as err:
        print(err)

@app.route("/admin/reject/spd/<int:id>")
def RejectedSPD(id):
    try:
        SPDUPDATE_RES = DeleteServicePro(id=id,db=DB)
        if SPDUPDATE_RES == "deleted updated":
            return redirect('/admin/verifysp')
        return redirect('/admin/verifysp')    
    except Exception as err:
        print(err)
        return "err"

@app.route('/admin/logindetails',methods=["POST","GET"])
def adminLogindetails():
    if request.method == "POST":
        admincen = request.form
        responsevalidate = loginverifying(admincen.get("user"),admincen.get("pass"))
        if responsevalidate.get('status') == "success":
            restoken = setterToken(3600)
            if restoken == "success":
                return redirect('/admin/dashboard')
            else:
                return Index(Error="Token Error")
        elif responsevalidate.get('status') == 'invalid username':
            print("username")
            return Index(Error="invalid username")
        else:
            print("password")
            return Index(Error="invalid password")
        
@app.route('/admin/logout')
def AdminLogout():
    file = open('./Store/token.txt','+w')
    file.write("")
    app.config["LOGIN_STATUS"] = None
    return redirect("/login")
        
# form action for admin

@app.route('/admin/addservice/post',methods=["POST","GET"])
def AdminAddService():
    try:
        addFormData = request.form
        ImageData = request.files.get("service_icon")
        filename = secure_filename(ImageData.filename)
        fileexten = ExtensionSplitter(filename)
        if filename is not None and fileexten is not None:
            finalfilename = singleName(addFormData.get("service_name"))+"."+fileexten
            ImageData.save(path.join(app.config.get("UPLOAD_SERVICE_IMAGE_PATH"),finalfilename))
            service = insertServiceTable(
                DB,
                name=addFormData.get("service_name"),
                cat=int(addFormData.get("service_category")),
                createdate=str(date.today()),
                imgpath=f'{path.join(app.config.get("UPLOAD_SERVICE_IMAGE_PATH"))}/{finalfilename}'
                )
            
            # print(addFormData)
            return redirect('/admin/dashboard')
        else:
            service = insertServiceTable(
                DB,
                name=addFormData.get("service_name"),
                cat=addFormData.get("service_category"),
                createdate=str(date.today())
                )
            return {"res":"added successfully"}
    except Exception as err:
        return {"res":err}

# Set Category 

@app.route('/admin/addcategory',methods=["POST","GET"])
def Addcategory():
    try:
        cat_name = request.form.get("cat_name")
        cat_image = request.files.get("cat-image")
        filename = secure_filename(cat_image.filename)
        fileexten = ExtensionSplitter(filename)
        if cat_name is not None and fileexten is not None:
            finalfilename = singleName(cat_name)+"."+fileexten
            cat_image.save(path.join(app.config.get("UPLOAD_CATEGORY_IMAGE_PATH"),finalfilename))
            AddCategory(DB,cat_name)
            return redirect('/admin/dashboard')
        return {"res":"empty value"}
    except Exception as err:
        print(err)


def AdminSearchFilter(accountname,data,action):
    finalData = []
    lenword = len(accountname)
    if action == "client":
        for x in data:
            word = x.username[0:lenword].upper()
            if word == accountname.upper():
                finalData.append(x)
        return finalData
    else:
        for x in data:
            word = x.sp_email[0:lenword].upper()
            if word == accountname.upper():
                finalData.append(x)
        return finalData

@app.route("/client/sp/view")
def DisplayClientSpView():
    try:
        clientdata = ClientAllData(db=DB)
        serviceData = GetServiceProDetailsClient(db=DB,action="admin")
        queryargs = request.args
        if list(queryargs) == []:
            return render_template("clientsp.html",client=clientdata["logindetails"],service=serviceData,err=None)
        
        elif list(queryargs.keys())[0] == "search-client":
            filterclient = AdminSearchFilter(queryargs["search-client"],data=clientdata["logindetails"],action="client")
            if filterclient == []:
                return render_template("clientsp.html",client=filterclient,service=serviceData,err="No user founded!")
            else:
                 return render_template("clientsp.html",client=filterclient,service=serviceData,err=None)
        
        elif list(queryargs.keys())[0] == "search-sp":
            filterclient = AdminSearchFilter(queryargs["search-sp"],data=serviceData,action="sp")
            if filterclient == []:
                return render_template("clientsp.html",client=clientdata["logindetails"],service=filterclient,err="No user founded!")
            else:
                 return render_template("clientsp.html",client=clientdata["logindetails"],service=filterclient,err=None)
        
        else:
            return render_template("clientsp.html",client=clientdata["logindetails"],service=serviceData)
    except Exception as err:
        print(err)
        return "err"



def clientfilterfromdb(data,cid):
    try:
        finalClient = {"login":[],"personal":[],"address":[]}
        # login filter.......
        for i in data["logindetails"]:
            if i.id == cid:
                finalClient["login"].append(i)
        # personal details......

        for i in data["personaldetails"]:
            if i.clientId == cid:
                finalClient["personal"].append(i)
            
        # address details......

        for i in data["address"]:
            if i.c_id == cid:
                finalClient["address"].append(i)

        return finalClient
    except Exception as err:
        print(err)


@app.route("/adminview/<string:viewtype>/<int:id>")
def viewAllDetails(viewtype,id):
    try:
        if viewtype == "client":
            clientdata = ClientAllData(db=DB)
            final = clientfilterfromdb(data=clientdata,cid=id)
            if len(final["login"]) > 0:
                orders =ClassObjToDict(type="orderclient",data=GetDataOrder(db=DB,action="client",mail=final["login"][0].username)) 
                return render_template('clientview.html',clientdata=final,orders=orders)
            else:
                orders =ClassObjToDict(type="orderclient",data=GetDataOrder(db=DB,action="client",mail="praveencattie@gmail.com".username)) 
                return  render_template('clientview.html',clientdata=final,orders=orders)
        else:
            spd = ClassObjToDict(type="spd",data=GetServiceProDetailsClient(db=DB,action="adminview",id=id))
            orders = ClassObjToDict(type="orderclient",data=GetDataOrder(db=DB,action="servicepro",mail=spd[0]["sp_email"]))
            return render_template('serviceview.html',spd=spd[0],orders=orders)
    except Exception as err:
        print(err)
        return "err"

@app.route("/admin/delete/<string:action>/<int:id>")
def deleteType(action,id):
    try:
        if action == "ser":
            dele = ServiceAccountDelete(db=DB,id=id)
            if dele == "deleted":
                return redirect("/client/sp/view")
            return redirect("/client/sp/view")
    except Exception as err:
        print(err)






def start():
    app.run(port=PORT,debug=True)
    


