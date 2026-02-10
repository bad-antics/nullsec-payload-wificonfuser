"""WiFi Confuser Core"""
import random,string,json,time,os

class SSIDGenerator:
    TEMPLATES={"generic":["Free WiFi","Guest Network","Public WiFi"],
               "business":["Starbucks WiFi","McDonalds Free","Airport WiFi"],
               "technical":["HP-Print-{rand}","DIRECT-{rand}","xfinitywifi"]}
    
    def generate_random(self,count=10,max_length=32):
        ssids=[]
        for _ in range(count):
            length=random.randint(5,max_length)
            ssid="".join(random.choices(string.ascii_letters+string.digits+" -_",k=length))
            ssids.append(ssid.strip())
        return ssids
    
    def generate_themed(self,theme="generic",count=10):
        templates=self.TEMPLATES.get(theme,self.TEMPLATES["generic"])
        ssids=[]
        for i in range(count):
            template=random.choice(templates)
            ssid=template.replace("{rand}","".join(random.choices(string.ascii_uppercase+string.digits,k=4)))
            ssids.append(ssid)
        return ssids
    
    def generate_similar(self,target_ssid,count=5):
        variants=[]
        for i in range(count):
            variant=target_ssid
            if random.random()>0.5: variant=variant.replace("o","0").replace("l","1").replace("e","3")
            else: variant=variant+" "+random.choice(["5G","Guest","Free","2.4G","Ext"])
            variants.append(variant)
        return variants
