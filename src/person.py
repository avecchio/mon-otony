from mesa import Agent

class Person(Agent):
    def __init__(self, unique_id, model, skill=1.0):
        super().__init__(unique_id, model)
        self.skill = skill
        self.income = 0
        self.wealth = 0
        self.employer = None

    def step(self):
        if self.employer:
            wage = self.employer.pay_wage(self)
            self.income += wage
            self.wealth += wage
