# class Solution:
#     def binarySearch(self):

#
# print(Solution().binarySearch(myList, 8))


class Solution:
    def binarySearch(self, list, target):
        leftPointer = 0
        rightPointer = len(list) - 1

        while leftPointer <= rightPointer:
            mid = (leftPointer + rightPointer) // 2
            possibleTarget = list[mid]

            if possibleTarget == target:
                return mid
            elif possibleTarget > target:
                rightPointer = mid - 1
            else:
                leftPointer = mid + 1

        return None



# 128 NOMES NA LISTA
contactList = ["Ana", "Beatriz", "Carlos", "Daniel", "Eduardo", "Fernanda", "Gabriel", "Helena",
    "Igor", "João", "Karen", "Lucas", "Maria", "Nina", "Otávio", "Paula",
    "Rafaela", "Sofia", "Tiago", "Vitor", "Yasmin", "Arthur", "Bruna", "Caio",
    "Diego", "Elisa", "Felipe", "Giovana", "Hugo", "Isabela", "Julia", "Kauan",
    "Larissa", "Matheus", "Natália", "Pedro", "Rafa", "Sara", "Tales", "Vinicius",
    "Willian", "Yuri", "Aline", "Bruno", "Clara", "Davi", "Elias", "Fábio",
    "Gustavo", "Heitor", "Ingrid", "Jonas", "Kamila", "Lívia", "Mário", "Nicole",
    "Olívia", "Paulo", "Ruan", "Sérgio", "Tainá", "Vera", "Yago", "Alice",
    "Bianca", "César", "Débora", "Emanuel", "Fátima", "Gisele", "Henrique", "Iara",
    "Jéssica", "Kaio", "Leandro", "Mirela", "Noah", "Pietra", "Rogério", "Simone",
    "Tomás", "Valentina", "Wagner", "Yuri", "Adriana", "Breno", "Camila", "Douglas",
    "Esther", "Flávia", "Giulio", "Helder", "Ian", "Joana", "Kelly", "Luana",
    "Marcelo", "Nicole", "Orlando", "Patrícia", "Renan", "Silvia", "Talita", "Vanessa",
    "Wesley", "Yanca", "Afonso", "Bárbara", "Cláudio", "Denis", "Emilly", "Fernando",
    "Greta", "Hélio", "Iago", "Joice", "Kevin", "Luan", "Melissa", "Natanael",
    "Pablo", "Rodrigo", "Samuel", "Tereza", "Victor", "William", "Zeca", "Zoe"] # 128 NOMES NA LISTA

print(f"Nome encontrado no índice: {Solution().binarySearch(contactList, 'Daniel')}")































