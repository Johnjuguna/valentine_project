import yagmail

sender_email = "jn6028293@gmail.com"
app_password = "your_app_password"  # Use Gmail App Password

receiver_email = "mohamudpale@gmail.com"

subject = "💖 Open Your Valentine 💖"

body = """
Hi Joy 💕

Someone sent you something special...

Click here to open it:
http://yourwebsite.com/valentine.html

💌
"""

yag = yagmail.SMTP(sender_email, app_password)
yag.send(receiver_email, subject, body)

print("Valentine email sent 💘")
