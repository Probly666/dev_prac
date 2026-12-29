import json
import argparse
from dataclasses import dataclass,asdict

parser=argparse.ArgumentParser(
    description="json"
)
parser.add_argument(
     "--json",
     action="store_true",
     help="export in json file"
)
parser.add_argument(
     "--quiet",
     action="store_true",
     help="no output"
)
parser.add_argument(
     "--all",
     action="store_true",
     help="evrything"
)
args=parser.parse_args()
@dataclass
class Finding:
    id: str
    title: str
    severity:str
    description:str
    recommendations:str

object1=Finding("SSH-001","Root login enabled","HIGH","everyone cam login as a root","change configuration")
object2=Finding("SSH-002","password auntefication enabled","MEDIUM","sdkjfsoidjfosdj","change configuration")

def check_root_login():
    return object1
def check_password_auth():
    return object2
registry={
    "check_root":check_root_login,
    "check_passwd":check_password_auth
}
results=[]

if args.all:
    for name,function in registry.items():
            result=asdict(function())
            results.append(result)
        
else:
    result=asdict(registry["check_root"]())
    results.append(result)

json_output=json.dumps(results,indent=4)
with open("report.json","w") as file:
    file.write(json_output)
if not  args.quiet:
     if args.json:
          print(json_output)
     else:
        for i in results:
            print("[",i["severity"],"]",i["title"]) 


#         with open("report.json","w") as file:
#             file.write(json_output)
            
#     else:
#         with open("report.json","w") as file:
#             file.write(json_output)
# # else:
#     for i in results:
#         print("[",i["severity"],"]",i["title"])
#     with open("report.json","w") as file:
#         file.write(json_output)