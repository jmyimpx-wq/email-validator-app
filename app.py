import streamlit as st
import re
import dns.resolver
import smtplib

st.title("Email Validator App")
st.write("This app validates emails using regex, MX record, and SMTP checks.")

email = st.text_input("Enter email to validate:")

def validate_email_regex(email):
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, email) is not None

def validate_mx_record(domain):
    try:
        dns.resolver.resolve(domain, 'MX')
        return True
    except Exception:
        return False

def validate_smtp(email):
    domain = email.split('@')[1]
    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        mx_record = str(mx_records[0].exchange)
        server = smtplib.SMTP(timeout=10)
        server.connect(mx_record)
        server.helo("example.com")
        server.mail("test@example.com")
        code, _ = server.rcpt(email)
        server.quit()
        return code == 250
    except Exception:
        return False

if email:
    st.write("### Validation Results:")
    regex_valid = validate_email_regex(email)
    st.write("✅ Regex Check:" if regex_valid else "❌ Regex Check Failed")

    domain = email.split('@')[-1]
    mx_valid = validate_mx_record(domain)
    st.write("✅ MX Record Found:" if mx_valid else "❌ No MX Record Found")

    if regex_valid and mx_valid:
        smtp_valid = validate_smtp(email)
        st.write("✅ SMTP Deliverable:" if smtp_valid else "❌ SMTP Validation Failed")
    else:
        st.write("⚠️ Skipped SMTP validation due to failed regex/MX check.")
