# main.py
import stats, engine
if __name__ == '__main__':
    running = True
    squad = engine.select(stats.lookup.unit_id("units"))
    x = stats.Unit(squad, 0)
    print(vars(x))
    for model in x.models:
        print(vars(model))
    while running:
        pass
    engine.ui.running = False