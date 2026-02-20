import smtplib
import os
from email.message import EmailMessage

import pywhatkit as kit
import os

def send_free_whatsapp(phone_number, name, date, time_str):
    """Sends a free WhatsApp message using the candidate's phone number."""
    # Clean the phone number and ensure it has a country code
    # If it starts with 0, we assume it's a local Bangladesh number (+880)
    clean_number = "".join(filter(str.isdigit, phone_number))
    if clean_number.startswith('0'):
        clean_number = f"+880{clean_number[1:]}"
    elif not clean_number.startswith('+'):
        clean_number = f"+{clean_number}"

    message = f"Hi {name}, you have been shortlisted! Interview on {date} at {time_str}. Check your email for the meeting link."

    try:
        # Opens WhatsApp Web and sends message automatically
        # wait_time=15 gives the page time to load; tab_close=True cleans up after
        kit.sendwhatmsg_instantly(clean_number, message, wait_time=15, tab_close=True)
        print(f"WhatsApp message sent to {name}")
    except Exception as e:
        print(f"WhatsApp failed for {name}: {e}")

# Common carrier gateways for Email-to-SMS
SMS_GATEWAYS = [
    "txt.att.net",          # AT&T
    "vtext.com",            # Verizon
    "tmomail.net",          # T-Mobile
    "messaging.sprintpcs.com" # Sprint
]

def send_interview_email(recipient_email, candidate_name, date, time, location):
    msg = EmailMessage()
    msg['Subject'] = f"Interview Invitation - {candidate_name}"
    msg['From'] = os.getenv("EMAIL_USER")
    msg['To'] = recipient_email

    body = f"""
    Dear {candidate_name},

    We have reviewed your application and would like to invite you for an interview.

    Details:
    Date: {date}
    Time: {time}
    Location: {location}

    Please reply to this email to confirm your attendance.

    Best regards,
    Recruitment Team
    """
    msg.set_content(body)

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(os.getenv("EMAIL_USER"), os.getenv("EMAIL_PASS"))
            smtp.send_message(msg)
        print(f"Email sent to: {recipient_email}")
    except Exception as e:
        print(f"Email error for {candidate_name}: {e}")

def send_free_sms(phone_number, candidate_name, date, time):
    """Sends a short text alert via Email-to-SMS gateways."""
    # Remove non-numeric characters from phone string
    clean_number = "".join(filter(str.isdigit, phone_number))
    
    user = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")

    for gateway in SMS_GATEWAYS:
        msg = EmailMessage()
        msg['From'] = user
        msg['To'] = f"{clean_number}@{gateway}"
        msg.set_content(f"Hi {candidate_name}, you are shortlisted! Interview on {date} at {time}. Check email for details.")

        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(user, password)
                smtp.send_message(msg)
        except:
            continue # Try next gateway if one fails
    print(f"SMS alert triggered for {candidate_name}")