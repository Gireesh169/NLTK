email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
url_pattern = r'https?://(?:www\.)?[a-zA-Z0-9./-]+'
phone_pattern = r'\+?\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}'
date_pattern = r'\b\d{4}[-/]\d{1,2}[-/]\d{1,2}\b'
time_pattern = r'\b\d{1,2}:\d{2}(?::\d{2})?\s?(?:AM|PM)?\b'
ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
postal_code_pattern = r'\b\d{5}(?:-\d{4})?\b'
credit_card_pattern = r'\b(?:\d{4}[- ]?){3}\\d{4}\b'
Social_Security_Number_pattern = r'\b\d{3}-\d{2}-\d{4}\b'
currency_pattern = r'\b\$?\d{1,3}(?:,\d{3})*(?:\.\d{2})?\b'


