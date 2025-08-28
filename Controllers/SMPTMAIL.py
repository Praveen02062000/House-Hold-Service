import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText



def SendMailSMTP(clientmail,sub,msgs):
    try:
        smail = "notelipicka1106@gmail.com"
        server = smtplib.SMTP('smtp.gmail.com',587,timeout=120)
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(smail,'rulihwivfxaiiupj')

        
        msg = MIMEMultipart()
        msg['To'] = clientmail
        msg['Subject'] = sub
        msg['From'] = smail
        msg.attach(MIMEText(msgs,'html'))
      
        server.send_message(msg)
        server.quit()


        return {"status":"Done"}
    except Exception as err:
        print("err",err)
        return {"status":"error"}


# SendMailSMTP("praveencattie@gmail.com","hello buddy")


