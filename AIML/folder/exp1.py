class SmartHomeAgent():
    
    def __init__(self):
        self.temp = 25
        self.motion = False
        self.light = "low"
        self.smoke = False
        
    def sense(self , data):
        self.temp = data.get("temp", self.temp)
        self.motion = data.get("motion", self.motion)
        self.smoke = data.get("smoke", self.smoke)
        self.light = data.get("light", self.light)
        
    
    def think(self):
        
        action = [ ]
        
        if self.light == "low" and self.motion :
            action.append("Turn ON light")
            
        if self.temp <= 25 :
            action.append("Turn off a.c")
        elif self.temp > 25:
            action.append("Turn on a.c")
            
        if self.smoke :
            action.append("Alarm on ! smoke")
            
        return action
    
    def actuator(self , action):
        for act in action:
            print(act)
            

ai = SmartHomeAgent()
data = {"temp" : 21 , "motion" :True , "smoke" : True , "light" : "low"}

ai.sense(data)
act = ai.think()
ai.actuator(act)