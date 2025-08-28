import redis
from redis.commands.json import path


redisConnect = redis.Redis(host='redis-13609.c238.us-central1-2.gce.redns.redis-cloud.com',port=13609,password='igTFgsV0Etnsy5W87PnHxAiRjw2rqjeY')




def SetCart(id):
    try:
        redisConnect.json().set(id,path.Path.root_path(),[])
        return "Inserted successfully"
    except Exception as err:
        print(err)
        return "Error on setcart"
    


def GetCartData(id):
    try:
        cartdata = redisConnect.json().get(id)
        
        return {"status":"good","err":None,"rediscart":cartdata}
    except Exception as err:
        print(err)
        return {"status":"bad","err":"Error on getCart","data":None}
    


def InsertCart(id,data):
    try:
        redisConnect.json().arrappend(id,"$",data)
        return "inserted"
    except Exception as err:
        print(err)
        return "error on insert"
    
    

def DeleteCart(id,index):
    try:
        res = redisConnect.json().delete(id,f'$.[{index}]')
        print(res,id)
        print(type(index))
        return res
    except Exception as err:
        print(err)
        return "err on delete"


