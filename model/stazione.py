from dataclasses import dataclass


@dataclass
class Stazione():
    id: int
    nome: str
    localita: str
    attiva: bool

    def __str__(self):
        return f"{self.id} {self.nome} {self.localita} {self.attiva}"

    def __eq__(self, other):
        return self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)