from pprint import pprint
import requests
from credentials import SYMEDICAL_KEY

# API endpoint for children
url = "https://edu.symedical.com/SymedicalIUSOICRuntime/Relation/children"

params = {
    "catalog": "SYM_SNO_INT_USEXT",
    "code": "116141005",   # Abdominal hysterectomy
    "contentModel": "4ef5b2c1-7e75-433a-84a7-57d02df2c0d7",
    "includeDomainCharacteristics": False
}

headers = {
    "Authorization": f"Bearer {SYMEDICAL_KEY}"
}

def get_children():
    response = requests.get(url, headers=headers, params=params)
    print(response.url)

    if response.status_code == 200:
        data = response.json()

        for item in data:
            related = item["RelatedTerm"]

            print(f"\nTermDescription: {related['TermDescription']}")
            print(f"TermSourceCode: {related['TermSourceCode']}")


            omop = "Not available"
            if "ExternalCodes" in related:
                for code in related["ExternalCodes"]:
                    if code.get("Name") == "OMOP":
                        omop = code.get("Code")
            print(f"OMOP Code: {omop}")

    else:
        print("Error:", response.status_code)


if __name__ == '__main__':
    get_children()

