import smtplib
from email.message import EmailMessage
from string import Template
from pathlib import Path #os.path

html = Template(Path('index.html').read_text())
email = EmailMessage()
email['from'] = 'Cameron Finnie'
email['to'] = 'stateofthemetalunion@gmail.com'
email['subject'] = 'Pongus!'

email.set_content(html.substitute({'name': 'kelly'}), 'html')

with smtplib.SMTP(host='smtp.gmail.com', port=587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login('stateofthemetalunion@gmail.com', 'M3t@lupur@$$')
    smtp.send_message(email)
    print('I want you to spank me with a piece of bologna')