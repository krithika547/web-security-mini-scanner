import streamlit as st
import requests
from bs4 import BeaytifulSoup
import ss1
st,set_page_config(page_title="Web security scaanner",layout="wide")
st.title("Web Security Scanner")
st.write("Enter the URL to check for scanning common issues like 1.SQL INjection 2.XSS and missing security headers: ")
url=st.text_input("Enter website URL (EG:https://example.com):")

#1. SQL INJECTION CHECKING

'''-> It will breach out of a string selesct * from table where name='''

sql_payloads=["'","\""," ' OR 1=1--","\" or 1=1--","';","' OR '1'='1'"]
def test_sql_injection(base_url):
    