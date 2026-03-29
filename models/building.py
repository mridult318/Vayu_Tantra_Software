class Building:
    def __init__(self, height, length, width, storey_height):
        self.height = height
        self.length = length
        self.width = width
        self.storey_height = storey_height
        self.storeys = self.generate_storeys()

    def generate_storeys(self):
        n = int(self.height / self.storey_height)
        return [i * self.storey_height for i in range(1, n + 1)]
