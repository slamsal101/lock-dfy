import os
from flask import Flask, render_template_string
from flask_mail import Mail, Message

# --- Configuration Notes ---
# 1. Install necessary libraries: pip install Flask Flask-Mail
# 2. You MUST replace the 'MAIL_PASSWORD' below with the 16-character
#    App Password you generated in your Google account settings.

app = Flask(__name__)

# --- CONFIGURATION FOR GMAIL/GOOGLE WORKSPACE ---
# Since your email is likely managed by Google, we use these settings:
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False
app.config['MAIL_USERNAME'] = '021bscit017@sxc.edu.np'  # Your sending email address (and also the recipient in this demo)

# VVVVVVVV  REPLACE THIS WITH YOUR 16-CHARACTER APP PASSWORD  VVVVVVVV
app.config['MAIL_PASSWORD'] = 'mswj vnmp koba hsxc' # <-- Placeholder for your App Password
# ^^^^^^^^  REPLACE THIS WITH YOUR 16-CHARACTER APP PASSWORD  ^^^^^^^^

app.config['MAIL_DEFAULT_SENDER'] = 'Flask Demo <noreply@yourdomain.com>'

mail = Mail(app)

@app.route('/send-email')
def send_email():
    """Handles the email sending logic."""
    recipient = '021bscit017@sxc.edu.np' # The email will be sent here

    msg = Message(
        subject='[Passcode] Hello Admin!',
        recipients=[recipient],
        html=f"""
        <div style="font-family: sans-serif; padding: 25px; background-color: #f3f4f6; border-radius: 10px;">
            <h2 style="color: #2563eb; border-bottom: 2px solid #3b82f6; padding-bottom: 10px;">Hello Redikshya!</h2>
            <p style="font-size: 16px; line-height: 1.5;">This email was successfully sent from your Flask application, *ap.py*, using your confirmed App Password and Flask-Mail.</p>
            <p style="font-size: 16px; line-height: 1.5;">You are now ready to integrate email functionality into your Lockify project!</p>
            <p style="margin-top: 20px;">Regards,<br>Your Flask Server</p>
        </div>
        """,
        body="Hello Admin! Your passcode is redikshya22"
    )

    try:
        # Send the message
        mail.send(msg)
        print(f"Successfully sent email to {recipient}")
        return f'<div style="font-family: sans-serif; text-align: center; padding: 50px;"><h1 style="color: #10b981;">Success!</h1><p>Email sent to {recipient}. Check your inbox.</p><p><a href="/" style="color: #2563eb;">Go Back</a></p></div>'
    except Exception as e:
        # Log the error and return a failure message
        print(f"ERROR: Email failed to send. Details: {e}")
        # Display a custom error message on the screen
        return f'<div style="font-family: sans-serif; text-align: center; padding: 50px;"><h1 style="color: #ef4444;">Error!</h1><p>Email failed to send. This usually means the App Password or SMTP settings are wrong.</p><p>Error Detail: {e}</p><p><a href="/" style="color: #2563eb;">Go Back</a></p></div>'


if __name__ == '__main__':
    app.run(debug=True)
