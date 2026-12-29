class Pet:
    def __init__(self, name, kind, age):
        self.name = name
        self.kind = kind
        self.age = age

    def __repr__(self):
        return f"Pet('{self.name}', '{self.kind}', {self.age})"

    def __eq__(self, other):
        if not isinstance(other, Pet):
            return NotImplemented
        return self.name == other.name and self.kind == other.kind

    def __lt__(self, other):
        if not isinstance(other, Pet):
            return NotImplemented
        return self.age < other.age

<<<<<<< Updated upstream



=======
>>>>>>> Stashed changes
rex = Pet("Rex", "dog", 3)
other_rex = Pet("Rex", "dog", 3)
older_rex = Pet("Rex", "dog", 4)
pets = [Pet("Rex", "dog", 3), Pet("Mia", "cat", 1), Pet("Tom", "cat", 7)]


<<<<<<< Updated upstream
=======

>>>>>>> Stashed changes
print(rex == other_rex)
print(rex == older_rex)
print(rex is other_rex)

<<<<<<< Updated upstream

=======
>>>>>>> Stashed changes
group = [rex]

print(other_rex in group)
print(group.count(other_rex))

<<<<<<< Updated upstream

=======
>>>>>>> Stashed changes
print(sorted(pets))
print(min(pets))
print(max(pets))

print(rex == "Rex")


<<<<<<< Updated upstream

# Zonder de controle op isinstance(other, Pet) gaf 'rex == "Rex"' een AttributeError:e
=======
# Zonder isinstance-controle in __eq__ gaf dit een AttributeError.
>>>>>>> Stashed changes
