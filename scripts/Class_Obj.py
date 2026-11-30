class Planet:
    def __init__(self, name, planet_type, star):
        if isinstance(name,(str)):
            self.name=name
        else:
            raise TypeError('name, planet type, and star must be strings')
        if isinstance(planet_type,(str)):
            self.planet_type=planet_type
        else:
            raise TypeError('name, planet type, and star must be strings')
        if isinstance(star, str):
                self.star=star
        else:
            raise TypeError('name, planet type, and star must be strings')

        if name == '':
            raise ValueError('name, planet_type, and star must be non-empty strings')
        else:
            self.name = name

        if self.planet_type == '':
            raise ValueError('name, planet_type, and star must be non-empty strings')
        else:
            self.planet_type = planet_type

        if self.star == '':
            raise ValueError('name, planet_type, and star must be non-empty strings')
        else:
            self.star = star
    def __str__(self):
        return f'Planet: {self.name} | Type: {self.planet_type} | Star: {self.star}'
    def orbit(self):
        return f'{self.name} is orbiting around {self.star}...'

planet_1 = Planet("Mercury", "Ice", "Sun")
planet_2 = Planet("Venus", "Acid", "Sun")
planet_3 = Planet("Earth", "Rock", "Sun")

print(planet_1)
print(planet_2)
print(planet_3)

print(planet_1.orbit())
print(planet_2.orbit())
print(planet_3.orbit())
