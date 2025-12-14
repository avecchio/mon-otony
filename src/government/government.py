class Government(Agent):
    def __init__(self, unique_id, model,
                 income_tax_rate=0.2,
                 corporate_tax_rate=0.25):
        super().__init__(unique_id, model)
        self.income_tax_rate = income_tax_rate
        self.corporate_tax_rate = corporate_tax_rate
        self.revenue = 0

    def tax_income(self, income):
        return income * self.income_tax_rate

    def tax_corporate(self, revenue):
        return revenue * self.corporate_tax_rate
