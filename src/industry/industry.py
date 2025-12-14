class Industry(Agent):
    def __init__(self, unique_id, model, productivity=1.0, price=1.0):
        super().__init__(unique_id, model)
        self.productivity = productivity
        self.price = price
        self.workers = []
        self.revenue = 0
        self.wage_bill = 0
        self.profit = 0

    def hire(self, worker):
        self.workers.append(worker)
        worker.employer = self

    def produce(self):
        output = self.productivity * len(self.workers)
        self.revenue = output * self.price
        return output

    def pay_wage(self, worker):
        wage = self.model.base_wage * worker.skill
        self.wage_bill += wage
        return wage

    def compute_profit(self):
        taxes = self.model.government.tax_corporate(self.revenue)
        self.profit = self.revenue - self.wage_bill - taxes
        self.model.government.revenue += taxes
