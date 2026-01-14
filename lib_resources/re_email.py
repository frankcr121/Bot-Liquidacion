from lib_resources.Google import Create_Service
import base64
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os

def enviar_email(to, subject, message_text):
    CLIENT_SECRET_FILE = "./credentials/credentials_oauth.json"
    API_NAME = "gmail"
    API_VERSION = "v1"
    SCOPES = ["https://mail.google.com/"]

    service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
    message = MIMEMultipart()
    message['to'] = to
    message['subject'] = subject

    message.attach(MIMEText(message_text))

    raw_string = base64.urlsafe_b64encode(message.as_bytes()).decode()
    mensaje = service.users().messages().send(userId = "me", body = {"raw": raw_string}).execute()
    return print("Mensaje Enviado")

def enviar_email_pdf(to, subject, message_text,attachment_dir):
  CLIENT_SECRET_FILE = "./credentials/credentials_oauth.json"
  API_NAME = "gmail"
  API_VERSION = "v1"
  SCOPES = ["https://mail.google.com/"]

  service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
  
  # Crear el mensaje
  message = MIMEMultipart()
  message['to'] = to
  message['subject'] = subject
  message.attach(MIMEText(message_text, 'plain'))
  
  # Adjuntar archivos PDF desde la carpeta especificada
  if os.path.exists(attachment_dir):
      for file_name in os.listdir(attachment_dir):
          if file_name.lower().endswith('.pdf'):
              file_path = os.path.join(attachment_dir, file_name)
              with open(file_path, 'rb') as attachment_file:
                  part = MIMEBase('application', 'octet-stream')
                  part.set_payload(attachment_file.read())
              encoders.encode_base64(part)
              part.add_header(
                  "Content-Disposition",
                  f"attachment; filename={file_name}"
              )
              message.attach(part)
  else:
      print(f"La carpeta {attachment_dir} no existe.")
      return

  raw_string = base64.urlsafe_b64encode(message.as_bytes()).decode()
  service.users().messages().send(userId="me", body={"raw": raw_string}).execute()
  
  return print("Mensaje Enviado")

def enviar_email_html(to, subject, message_text):
  CLIENT_SECRET_FILE = "./credentials/credentials_oauth.json"
  API_NAME = "gmail"
  API_VERSION = "v1"
  SCOPES = ["https://mail.google.com/"]

  service = Create_Service(CLIENT_SECRET_FILE, API_NAME, API_VERSION, SCOPES)
  message = MIMEMultipart()
  message['to'] = to
  message['subject'] = subject
  message.attach(MIMEText(message_text, "html"))

  raw_string = base64.urlsafe_b64encode(message.as_bytes()).decode()
  mensaje = service.users().messages().send(userId = "me", body = {"raw": raw_string}).execute()
  return print("Mensaje Enviado")


  
