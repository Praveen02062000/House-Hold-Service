from sqlalchemy import create_engine,Column,Integer,String,ForeignKey,update,MetaData,Date
from sqlalchemy.orm import declarative_base,relationship,sessionmaker
from datetime import datetime



Engine = create_engine('sqlite:///househole.db',echo=True)
TableEng = MetaData()
Base = declarative_base()




class AdminTable(Base):
    __tablename__ = "admintable"

    id = Column(Integer,primary_key=True,autoincrement=True)
    username = Column(String,nullable=False)
    password = Column(String,nullable=False)



class ClientLogin(Base):
    __tablename__ = "clientlogintable"

    id = Column(Integer,primary_key=True,autoincrement=True)
    username = Column(String,nullable=False)
    password = Column(String,nullable=False)



class ServiceCategory(Base):
    __tablename__="ServiceCategory"

    id = Column(Integer,primary_key=True,autoincrement=True)
    category_name = Column(String,nullable=False)

class ServiceProTable(Base):
    __tablename__ = "ServiceProtable"

    id = Column(Integer,primary_key=True,autoincrement=True)
    sp_name = Column(String,nullable=False)
    sp_email = Column(String,nullable=False)
    sp_mobile = Column(String,nullable=False)
    sp_password = Column(String,nullable=False)
    sp_address = Column(String,nullable=False)
    sp_servicecat = Column(Integer,ForeignKey("ServiceCategory.id"))
    sp_serviceitem = Column(Integer,ForeignKey("Service.id"))
    sp_exper = Column(String,nullable=False)
    sp_price = Column(String,nullable=False)
    sp_locstate = Column(String,nullable=False)
    sp_loccity = Column(String,nullable=False)
    sp_Status = Column(String,nullable=False)


class Service(Base):
    __tablename__ = "Service"

    id = Column(Integer,primary_key=True,autoincrement=True)
    s_name = Column(String,nullable=False)
    s_catid = Column(Integer,ForeignKey("ServiceCategory.id"))
    s_imgpath = Column(String,nullable=True)
    s_createdate = Column(String)




class ClientDetails(Base):
    __tablename__ = "clientDetail"

    id = Column(Integer,primary_key=True,autoincrement=True)
    c_name = Column(String,nullable=False)
    c_DoorNo = Column(String,nullable=False)
    c_Street =Column(String,nullable=False)
    c_City = Column(String,nullable=False)
    c_landmark = Column(String,nullable=True)
    c_mobile = Column(String,nullable=False)
    c_id = Column(Integer,ForeignKey("clientlogintable.id"),nullable=False)
    c_location = Column(String,nullable=False)

class ClientPersonalDetails(Base):
    __tablename__ = "clientpersonaldetails"

    id = Column(Integer,primary_key=True,autoincrement=True)
    Name = Column(String,nullable=True)
    Gender = Column(String,nullable=True)
    Mobile = Column(String,nullable=True)
    clientId = Column(Integer,ForeignKey("clientlogintable.id"),nullable=False)



class OrderTable(Base):
    __tablename__ = "ordertable"
    order_id = Column(Integer,autoincrement=True,primary_key=True)
    client_id = Column(Integer,ForeignKey("clientlogintable.id"),nullable=False)
    sp_id = Column(Integer,ForeignKey("ServiceProtable.id"),nullable=False)
    address_id = Column(Integer,ForeignKey("clientDetail.id"),nullable=False)
    order_status = Column(String,nullable=False)
    order_date = Column(Date,nullable=False)
    order_comp_date = Column(Date,nullable=True)
    review = Column(String,nullable=True)
    sp_reply = Column(String,nullable=True)
    sp_price = Column(String,nullable=False)
    sp_rating = Column(String,nullable=True)


#exporting function to main application


def SessionDb():
    Base.metadata.create_all(Engine)
    sess = sessionmaker(bind=Engine)
    main = sess()
    return main

def insertServiceTable(db,name,cat,createdate,imgpath=None):
    try:
        service = Service(s_name=name,s_catid=cat,s_imgpath=imgpath,s_createdate=createdate)
        db.add(service)
        db.commit()
        db.close()
        return {"res":"inserted service"}
    except Exception as err:
        return {"res":err}
    
def InsertServiceProfAccount(db,name,email,mobile,exper,price,address,state,city,password,serviceCat,serviceItem):
    try:
        SPT = ServiceProTable(sp_name=name,
                              sp_email=email,
                              sp_mobile=mobile,
                              sp_password=password,
                              sp_address=address,
                              sp_servicecat=serviceCat,
                              sp_serviceitem=serviceItem,
                              sp_exper=exper,
                              sp_price=price,
                              sp_locstate=state,
                              sp_loccity=city,
                              sp_Status="Pending")
        db.add(SPT)
        db.commit()
        db.close()
        return {"res":"inserted serviceprof"}
    except Exception as err:
        print(err)

def AddCategory(db,cat_name):
    cat = ServiceCategory(category_name=cat_name)
    db.add(cat)
    db.commit()
    db.close()
    return None
    
def GetCategoryData(db):
    servicecatdata = db.query(ServiceCategory).all()
    return servicecatdata

def GetServiceDate(db):
    servicedata = db.query(Service).all()
    return servicedata

def GetServiceProDetails(db):
    servicePro = db.query(ServiceProTable).filter(ServiceProTable.sp_Status == "Pending").all()
    if len(servicePro) > 0:
        return servicePro
    else:
        return []

def GetIdServiceCat(db,value):
    ServiceId = db.query(ServiceCategory).filter(ServiceCategory.category_name == value).all()
    if len(ServiceId) > 0:
        return ServiceId[0]
    return None

def GetIdServiceItem(db,value):
    ServiceId = db.query(Service).filter(Service.s_name == value).all()
    if len(ServiceId) > 0:
        return ServiceId[0]
    return None

def ServiceProLoginData(db,email):
    Servicepro = db.query(ServiceProTable).filter(ServiceProTable.sp_email == email).all()
    if len(Servicepro) > 0:
        return Servicepro[0]
    return None

def CatName(db,id):
    finalresult = db.query(ServiceCategory).filter(ServiceCategory.id == id).all()
    if len(finalresult) > 0:
        return finalresult[0].category_name
    else:
        return "None"
    
def ServiceName(db,id):
    finalresult = db.query(Service).filter(Service.id == id).all()
    if len(finalresult) > 0:
        return finalresult[0].s_name
    else:
        return "None"
    
def GetServiceProDetailsClient(db,action,id=None,city=None):
    try:
        if action == "all":
            SPD = db.query(ServiceProTable).filter(ServiceProTable.sp_serviceitem == id,ServiceProTable.sp_Status == "VERIFIED",ServiceProTable.sp_loccity==city).all()
            return SPD
        elif action == "admin":
            SPD = db.query(ServiceProTable).all()
            return SPD
        elif action == "order":
            SPD = db.query(ServiceProTable).filter(ServiceProTable.id == id).all()
            return SPD
        elif action == "adminview":
            spd = db.query(ServiceProTable).filter(ServiceProTable.id == id).all()
            return spd
        return []
    except Exception as err:
        print(err)
        return err

def UpdateServiceProStatus(value,id,db):
    SPDUPDATE = db.query(ServiceProTable).filter_by(id = id).first()
    SPDUPDATE.sp_Status = value
    db.commit()
    return "success updated"    
    
def DeleteServicePro(id,db):
    findsp = db.query(ServiceProTable).filter_by(id = id).first()
    db.delete(findsp)
    db.commit()
    return "deleted success"

def CatDelete(id,db):
    find = db.query(ServiceCategory).filter_by(id=id).first()
    db.delete(find)
    db.commit()
    return "deleted success"

def ServiceItemDelete(id,db):
    find = db.query(Service).filter_by(id = id).first()
    db.delete(find)
    db.commit()
    return "delete success"



# client details

def ClientdetailsUpdate(db,action,id,name=None,gender=None,mobile=None):
    userID = db.query(ClientLogin).filter(ClientLogin.username == id).all()
    if action == "name-gender":
        if name and gender:
            ClientDetails = db.query(ClientPersonalDetails).filter_by(clientId = userID[0].id).first()
            ClientDetails.Name = name
            ClientDetails.Gender = gender
            db.commit()
            return "success"
    elif action == "mobile":
        ClientDetails = db.query(ClientPersonalDetails).filter_by(clientId = userID[0].id).first()
        ClientDetails.Mobile = mobile
        db.commit()
        return "success"
        
def ClientDetailsData(db,id):
        userID = db.query(ClientLogin).filter(ClientLogin.username == id).all()
        ClientDetails = db.query(ClientPersonalDetails).filter(ClientPersonalDetails.clientId == userID[0].id).all()
        return ClientDetails

def ClientcreateAccount(db,email,password):
    CheckEmail = db.query(ClientLogin).filter(ClientLogin.username == email).all()
    if len(CheckEmail) > 0:
        return "email found"
    else:
        ClientCreateAccount = ClientLogin(username=email,password=password)
        db.add(ClientCreateAccount)
        db.commit()
        db.close()
        return "success"
    
def ClientLoginDataGet(db,email):
    userdata = db.query(ClientLogin).filter(ClientLogin.username == email).all()
    return userdata

def ClientAllData(db):
    clientdata = {"logindetails":[],"personaldetails":[] ,"address":[]}
    clientdata["logindetails"] = db.query(ClientLogin).all()
    clientdata["personaldetails"] = db.query(ClientPersonalDetails).all()
    clientdata["address"] = db.query(ClientDetails).all()

    return clientdata

def AddressInsert(db,clientid,name,mobile,doorno,street,city,landmark,location):
    userID = db.query(ClientLogin).filter(ClientLogin.username == clientid).all()
    AddressObj = ClientDetails(c_name=name, c_DoorNo=doorno, c_Street = street, c_City = city, c_landmark = landmark, c_mobile = mobile,c_id = userID[0].id, c_location = location)
    db.add(AddressObj)
    db.commit()
    db.close()
    return "success"

def AddressData(db,mail):
    userID = db.query(ClientLogin).filter(ClientLogin.username == mail).all()
    data = db.query(ClientDetails).filter(ClientDetails.c_id == userID[0].id).all()

    return data

def AddressDataOrder(db,id):
    add = db.query(ClientDetails).filter(ClientDetails.id == id).all()
    return add

def AddressDelete(db,id):
    adddata = db.query(ClientDetails).filter_by(id = id).first()
    db.delete(adddata)
    db.commit()
    db.close()
    return "add delete success"

def ServiceProIdReturn(db,mail):
    data = db.query(ServiceProTable).filter(ServiceProTable.sp_email == mail).all()
    if len(data) > 0:
        return data[0].id
    return None

def ClientIdReturn(db,mail):
    user = db.query(ClientLogin).filter(ClientLogin.username == mail).all()
    return user[0].id

def priceFilter(db,mail):
    ser = db.query(ServiceProTable).filter(ServiceProTable.sp_email == mail).all()
    return ser[0].sp_price

def OrderInsert(db,cID,serID,addID,Price,DOR):
    add = OrderTable(client_id=cID,sp_id=serID,address_id=addID,order_status="requested",order_date=DOR,order_comp_date=None,review=None,sp_reply=None,sp_price=Price,sp_rating=None)
    db.add(add)
    db.commit()
    db.close()
    return "order insert"

def GetDataOrder(db,action,mail=None):
    if action == "client":
        clientId = ClientIdReturn(db=db,mail=mail)
        Orders = db.query(OrderTable).filter(OrderTable.client_id == clientId).all()
        return Orders
    elif action == "servicepro":
        serid = ServiceProIdReturn(db=db,mail=mail)
        serviceorder = db.query(OrderTable).filter(OrderTable.sp_id == serid).all() 
        return serviceorder
    elif action == "admin":
        order = db.query(OrderTable).all()
        return order

def ordersetter(db,id,value,action=None):
    if action is None:
        order = db.query(OrderTable).filter_by(order_id = id).first()
        order.order_status = value
        db.commit();
        return "updated"
    else:
        order = db.query(OrderTable).filter_by(order_id = id).first()
        order.order_status = value
        order.order_comp_date = datetime.now()
        db.commit();
        return "updated"

def OrderActionChange(db,action,id,review=None):
    try:
        if action == "accept":

            return ordersetter(db=db,id=id,value="assigned")
        
        elif action == "completed":

            return ordersetter(db=db,id=id,value='completed',action="com")
        
        elif action == "review submit":

            order = db.query(OrderTable).filter_by(order_id = id).first()
            order.review = review["review"]
            order.sp_rating = review["rating"]
            db.commit();
            return "review inserted"
        
        elif action == "reply submit":

            order = db.query(OrderTable).filter_by(order_id = id).first()
            order.sp_reply = review["reply"]
            db.commit();
            return "reply submit"

    except Exception as err:
        print(err)

def ServiceAccountDelete(db,id):
    try:
        find = db.query(ServiceProTable).filter_by(id = id).first()
        db.delete(find)
        findo = db.query(OrderTable).filter_by(sp_id = id).first()
        db.delete(findo)
        db.commit()
        return "deleted"
    except Exception as err:
        print(err)



def ServicePersonalUpdate(db,id,data):
    try:
        findser = db.query(ServiceProTable).filter_by(id=id).first()
        
        findser.sp_email = data["mail"]
        findser.sp_name = data["name"]
        findser.sp_mobile = data["mobile"]
        findser.sp_exper = data["exp"]
        findser.sp_price = data["price"]

        db.commit()
        db.close()

        return "done"
    except Exception as err:
        print(err)
        return None

