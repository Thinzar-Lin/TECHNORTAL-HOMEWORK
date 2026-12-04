class gym:
    def fitness(self,plan):
        def fitness_process(self,plan):
            pass

class upper_body(gym):
    def fitness(self, plan):
        print(f"Today Fitness plan is {plan}")

class lower_body(gym):
    def fitness(self, plan):
        print(f"Today Fitness plan is {plan}")

class cardio(gym):
    def fitness(self, plan):
        print(f"Today fitness plan is {plan}")

def fitness_process(gym,plan):
    gym.fitness(plan)

if __name__ == "__main__":
    print("--- Weight gain fitness plan ---")

    upperbody = upper_body()
    lowerbody = lower_body()
    cdo = cardio()

    fitness_process(upperbody,"UPPER-BODY(CHEST,SHOULDER,BICEP,TRICEP,BACK)")
    fitness_process(lowerbody,"LOWER-BODY(SQUAT,LEG EXTENSION,WALKING LUNGE)")
    fitness_process(cdo,"CARDIO")

