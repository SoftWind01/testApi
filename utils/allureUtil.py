import json

def allure_attach_response(response):
    if isinstance(response, dict):
        allure_response = json.dumps(response, ensure_ascii=False, indent=4)
    else:
        allure_response = response
    return allure_response