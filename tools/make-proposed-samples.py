"""Build the proposed (corrected) CARE-01 API responses in api-proposed/.
Run: python tools/make-proposed-samples.py"""
import json, os, pathlib
os.chdir(pathlib.Path(__file__).resolve().parent.parent / "api-proposed")
CS="https://www.ehealth.fgov.be/standards/fhir/core-clinical/CodeSystem/be-cs-belrai-score"
EXT="https://www.ehealth.fgov.be/standards/fhir/core/StructureDefinition/"
BASE="https://api.ehealth.fgov.be/belrai/v1/fhir"
SSIN={"system":"https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin","value":"85010112345"}
NURSE={"identifier":{"system":"https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/nihdi-professional","value":"41234567890"},"display":"Jan Janssens"}
BELRAI={"coding":[{"system":CS,"code":"BelRAI","display":"BelRAI"}]}
def common(eff,rec):
    return {"extension":[{"url":EXT+"be-ext-recorder","valueReference":NURSE},{"url":EXT+"be-ext-recorded-date","valueDateTime":rec}],
            "status":"final","category":[BELRAI]}
def score(eid,evid,code,cd,eff,rec,value,rc,rd,instr="Home Care"):
    o={"resourceType":"Observation","id":f"{evid}-{code}","language":"nl"}
    c=common(eff,rec); o["extension"]=c["extension"]
    o["identifier"]=[{"system":BASE+"/scores","value":f"{evid}-{code}"}]
    o["status"]="final"; o["category"]=[BELRAI]
    o["code"]={"coding":[{"system":CS,"code":code,"display":cd}]}
    o["subject"]={"identifier":SSIN}
    o["effectivePeriod"]={"start":eff,"end":eff}
    o["issued"]=rec.replace("T","T") 
    o["performer"]=[NURSE]
    o.update(value)
    o["interpretation"]=[{"coding":[{"system":CS,"code":rc,"display":rd}]}]
    o["derivedFrom"]=[{"reference":f"Observation/{evid}","display":instr}]
    return o
ADL="Activiteiten van het dagelijks leven (ADL)"
R={0:"Niet geactiveerd: het herstellen of het behouden van de functionele status om een ADL-terugval te voorkomen is geen prioriteit.",1:"Geactiveerd om achteruitgang te voorkomen.",2:"Geactiveerd op de mogelijkheid tot verbetering."}
hist=[("292","2026-04-01T09:00:00+02:00","2026-04-02T10:15:00+02:00",2),("348","2026-04-20T14:30:00+02:00","2026-04-21T08:45:00+02:00",1),("401","2026-08-10T10:00:00+02:00","2026-08-11T09:30:00+02:00",0)]
entries=[]
for ev,eff,rec,v in sorted(hist,key=lambda h:h[1],reverse=True):
    o=score(None,ev,"cADL",ADL,eff,rec,{"valueInteger":v},f"cADL_{v}",R[v])
    entries.append({"fullUrl":f"{BASE}/Observation/{o['id']}","resource":o,"search":{"mode":"match"}})
b={"resourceType":"Bundle","type":"searchset","total":3,
   "link":[{"relation":"self","url":BASE+"/Observation?code="+CS+"|cADL&subject:identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin|85010112345&_sort=-date&_count=10"}],
   "entry":entries}
json.dump(b,open("history-after.json","w",encoding="utf-8"),indent=2,ensure_ascii=False)
# GET evaluation with _include of its scores
ev={"resourceType":"Observation","id":"292","language":"nl"}
ev["extension"]=common(0,"2026-04-02T10:15:00+02:00")["extension"]
ev["identifier"]=[{"system":BASE+"/evaluations","value":"292"}]
ev["status"]="final"; ev["category"]=[BELRAI]
ev["code"]={"coding":[{"system":CS,"code":"HC","display":"Home Care"}]}
ev["subject"]={"identifier":SSIN,"display":"John Smith"}
ev["effectivePeriod"]={"start":"2026-04-01T09:00:00+02:00","end":"2026-04-01T09:00:00+02:00"}
ev["issued"]="2026-04-02T10:15:00+02:00"
ev["performer"]=[NURSE]
bmi=score(None,"292","sBMI","Body Mass Index (sBMI)","2026-04-01T09:00:00+02:00","2026-04-02T10:15:00+02:00",{"valueQuantity":{"value":28.5,"unit":"kg/m2","system":"http://unitsofmeasure.org","code":"kg/m2"}},"sBMI_interval_27_30","27-30")
adl=score(None,"292","cADL",ADL,"2026-04-01T09:00:00+02:00","2026-04-02T10:15:00+02:00",{"valueInteger":2},"cADL_2",R[2])
ev["hasMember"]=[{"reference":"Observation/292-sBMI"},{"reference":"Observation/292-cADL"}]
json.dump(ev,open("get-after.json","w",encoding="utf-8"),indent=2,ensure_ascii=False)
gb={"resourceType":"Bundle","type":"searchset","total":1,"link":[{"relation":"self","url":BASE+"/Observation?_id=292&_include=Observation:has-member"}],
    "entry":[{"fullUrl":BASE+"/Observation/292","resource":ev,"search":{"mode":"match"}}]+[{"fullUrl":BASE+"/Observation/"+o["id"],"resource":o,"search":{"mode":"include"}} for o in (bmi,adl)]}
json.dump(gb,open("get-include-after.json","w",encoding="utf-8"),indent=2,ensure_ascii=False)
# search of evaluations
ev2=json.loads(json.dumps(ev)); ev2["id"]="348"; ev2["identifier"][0]["value"]="348"; ev2["code"]["coding"][0]={"system":CS,"code":"AC-AA","display":"Acute care – Admission Assessment"}
ev2["effectivePeriod"]={"start":"2026-04-20T14:30:00+02:00","end":"2026-04-20T14:30:00+02:00"}; ev2["issued"]="2026-04-21T08:45:00+02:00"; ev2["extension"][1]["valueDateTime"]="2026-04-21T08:45:00+02:00"
ev2["hasMember"]=[{"reference":"Observation/348-cADL"}]
ev3=json.loads(json.dumps(ev)); ev3["id"]="401"; ev3["identifier"][0]["value"]="401"
ev3["effectivePeriod"]={"start":"2026-08-10T10:00:00+02:00","end":"2026-08-10T10:00:00+02:00"}; ev3["issued"]="2026-08-11T09:30:00+02:00"; ev3["extension"][1]["valueDateTime"]="2026-08-11T09:30:00+02:00"
ev3["hasMember"]=[{"reference":"Observation/401-cADL"}]
sb={"resourceType":"Bundle","type":"searchset","total":3,"link":[
 {"relation":"self","url":BASE+"/Observation?category="+CS+"|BelRAI&subject:identifier=https://www.ehealth.fgov.be/standards/fhir/core/NamingSystem/ssin|85010112345&_count=20"}],
 "entry":[{"fullUrl":BASE+"/Observation/"+e["id"],"resource":e,"search":{"mode":"match"}} for e in (ev3,ev2,ev)]}
json.dump(sb,open("search-after.json","w",encoding="utf-8"),indent=2,ensure_ascii=False)
