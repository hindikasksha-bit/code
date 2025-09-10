import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os

# Sender and receiver
sender_email = "hindikasksha@gmail.com"
receiver_email = "usaidahmedaejaz@gmail.com"
password = "fnek fzmx njai juaa"  # Gmail App Password (not your Gmail login)
# fnek fzmx njai juaa

# Create email
msg = MIMEMultipart()
msg["From"] = sender_email
msg["To"] = receiver_email
msg["Subject"] = "Upload the Cat Video to the Channel Tiny Tales "

# Email body
body = "Hello, please find attached the video and JSON file."
msg.attach(MIMEText(body, "plain"))

# Attach MP4 file
mp4_path = "/workspace/auto/data/output_with_bgm.mp4"
if os.path.exists(mp4_path):
    with open(mp4_path, "rb") as f:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(mp4_path)}")
        msg.attach(part)

# Attach JSON file
json_path = "/workspace/auto/data/prompts.json"
if os.path.exists(json_path):
    with open(json_path, "rb") as f:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(f.read())
        encoders.encode_base64(part)
        part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(json_path)}")
        msg.attach(part)

# Send email via Gmail SMTP
with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(sender_email, password)
    server.sendmail(sender_email, receiver_email, msg.as_string())

print("✅ Email with attachments sent successfully!")
