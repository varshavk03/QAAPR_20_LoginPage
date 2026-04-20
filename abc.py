import time

from selenium import webdriver

driver = webdriver.Chrome()

# Print session ID
print("Session ID:", driver.session_id)

driver.get("https://www.amazon.in/")

cookies = driver.get_cookies() # Collects all the cookies and store that in a variables
print("Length before adding a cookie: ", len(cookies)) # Number of cookies have been collected

print(cookies) # prints all the cookie pair

#Adding new cookie to the browser
#First add cookie name and value to the variable
cookie = {'name':'Dec14','value':'123456'}

driver.add_cookie(cookie) #This will add the cookie to the browser

#Everytime when we alter add/remove the cookies
#We need to get all the cookies
cookies = driver.get_cookies()
print("Length After adding: ", len(cookies))
print(cookies)
#check in the output where my cookie is created

'''
Delete the cookie based on the name
If we know the name of the cookie it is much easier to delete the cookie
'''

driver.delete_cookie('Dec14')

time.sleep(3) #hard wait
cookies = driver.get_cookies()
print("After deleting: ", len(cookies))
print(cookies)
driver.delete_all_cookies()
print(len(cookies))
print(cookies)
driver.get_cookies()
print(cookies)

driver.quit()