import os
import requests
from canvasapi import Canvas
import json

canvas_token = os.getenv('Canvas_token')
pwd = os.getenv('pwd')
payload = {
    'inUserName': '806206',
    'inUserPass': '${pwd}'
}
user_id = '806206'
payload = {'type': 'StudentEnrollment'}
LOGIN_URL = "https://sequoia.instructure.com/doc/api/live"
base_url = "https://canvas.instructure.com/api/v1"
headers = {'Authorization': 'Bearer canvas_token',}
#testing = requests.get(header "https://canvas.instructure.com/api/v1")
files = [('server', '*'),]
resp = requests.get(base_url, headers=headers, files=files, verify=False)

courses = requests.get("https://canvas.instructure.com/api/v1/courses?access_token=" + canvas_token)
accounts = requests.get("https://canvas.instructure.com/api/v1/users?access_token=" + canvas_token)
#print(courses.text)
my_headers = {'Authorization' : 'Bearer {canvas}'}
canvas = Canvas(LOGIN_URL, canvas_token)
#accounts = canvas.get_accounts()
#print(accounts.text)
#user = canvas.get_user(806206)

#print(accounts[0])
#print(accounts[1])

#for i in accounts:
 # print(i)
#user = canvas.get_user(806206)
#course = canvas.get_course(174000)
#print(course)
#print(canvas.get_user(user_id))
#print(canvas.get_course(174000))
#print(canvas.get_user('806206'))