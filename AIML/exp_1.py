


class SmartHomeAgent:

    def __init__(self):
        self.temperature = 24       
        self.motion_detected = False      
        self.smoke_detected = False     
        self.light_level = "low"

    def sense(self, sensors):
        self.temperature = sensors.get("temperature", self.temperature)
        self.motion_detected = sensors.get("motion", False)
        self.smoke_detected = sensors.get("smoke", False)
        self.light_level = sensors.get("light", "low")

    def think(self):

        actions = []

        if self.temperature > 25:
            actions.append("Turn on AC")
        elif self.temperature < 22:
            actions.append("Turn on Heater")

        if self.smoke_detected:
            actions.append("Trigger Alarm")

        if self.motion_detected and self.light_level == "low":
            actions.append("Turn on Lights")

        return actions

    def act(self, actions):
        for action in actions:
            print(f"Executing: {action}")


agent = SmartHomeAgent()
sensor_data = {"temperature": 24, "motion": False, "smoke": True, "light": "high"}
agent.sense(sensor_data)
actions = agent.think()
agent.act(actions)


