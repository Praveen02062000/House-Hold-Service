from celery import shared_task
from time import sleep
import pandas as pd

@shared_task(ingore_result=True)
def add(x,y):
    sleep(20)
    return x+y



@shared_task(ingore_result=True)
def GETCSVFILE(data):
    df = pd.DataFrame.from_dict(data)
    df = (df.T)
    df.to_excel("./Controllers/static/Excel/data.xlsx")
    sleep(1)
    return "Done"