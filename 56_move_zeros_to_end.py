
class MoveZeros:
    def __init__(self, l):
        self.l = l

    def moveZeros(self):
        non_zeros = [x for x in self.l if x != 0]
        zeros = [x for x in self.l if x == 0]
        return non_zeros + zeros

    def __str__(self):
        return str(self.moveZeros())

    def __repr__(self):
        return f"MoveZeros({self.l})"


if __name__ == "__main__":
    obj1 = MoveZeros([0, 1, 0, 2, 0, 3])
    obj2 = MoveZeros([4, 0, 5, 0, 2, 0, 8])

    print("Example 1:", obj1)
    print("Example 2:", obj2)
