model = EconomyModel()
for _ in range(50):
    model.step()

data = model.datacollector.get_model_vars_dataframe()
print(data.tail())
