class ChangeCalc:
    def __init__(self, denominations):
        self._denominations = denominations

    @property
    def denominations(self, j):
        return self._denominations
    
    @denominations.setter
    def denominations(self, val):
        self._denominations = sorted(val, reversed= True) 

    def Change(self, given, charge):
        if given < charge:
            print("The bill provided is unsufficient")

        change = given - charge
        print(f"Change to return {change}")

        for denomin in self._denominations:
            count, change = divmod(change, denomin)
            if count > 0:
                print(f"{count} x {denomin}")

    def __str__(self):
        denomin, count = self.Change()
        return f"Your change {denomin} will be given {count} times"
        

denominations = [1000, 500, 100, 50, 10, 5, 2, 1]
v1 = ChangeCalc(denominations)
result = v1.Change(760, 600)

