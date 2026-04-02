import pandas as pd

url = "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"

htmlContent = pd.read_html(url, encoding='utf-8')
doNotPrintYet = False

column = "x-coordinate"

for idx, x in enumerate(htmlContent):
    #if x == column:
    #doNotPrintYet = True
    #if (doNotPrintYet) == True:
    print("index", idx)
    #print(vars(x), x)
    print(x)