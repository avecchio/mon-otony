from mesa import Model
from mesa.time import RandomActivation
from mesa.datacollection import DataCollector
import numpy as np

class EconomyModel(Model):
    def __init__(self, n_people=100, n_industries=3):
        self.schedule = RandomActivation(self)
        self.base_wage = 10

        # Government
        self.government = Government("gov", self)
        self.schedule.add(self.government)

        # Industries
        self.industries = []
        for i in range(n_industries):
            industry = Industry(
                f"industry_{i}",
                self,
                productivity=np.random.uniform(0.8, 1.2),
                price=np.random.uniform(0.9, 1.1)
            )
            self.industries.append(industry)
            self.schedule.add(industry)

        # People
        self.people = []
        for i in range(n_people):
            p = Person(
                f"person_{i}",
                self,
                skill=np.random.uniform(0.8, 1.2)
            )
            self.people.append(p)
            self.schedule.add(p)

        # Random hiring
        for p in self.people:
            np.random.choice(self.industries).hire(p)

        # Data collection
        self.datacollector = DataCollector(
            model_reporters={
                "TotalWages": lambda m: sum(p.income for p in m.people),
                "TotalProfits": lambda m: sum(i.profit for i in m.industries),
                "GovRevenue": lambda m: m.government.revenue,
                "GDP": lambda m: sum(i.revenue for i in m.industries)
            }
        )

    def step(self):
        # Reset accounting
        self.government.revenue = 0
        for i in self.industries:
            i.revenue = 0
            i.wage_bill = 0
            i.profit = 0

        # Production
        for i in self.industries:
            i.produce()

        # Pay wages
        for p in self.people:
            p.step()

        # Taxes + profits
        for i in self.industries:
            i.compute_profit()

        self.datacollector.collect(self)
