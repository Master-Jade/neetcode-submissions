class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i in range(len(operations)):
            n = len(record)
            if operations[i] == "C":
                record.remove(record[n-1])
            elif operations[i] == "+":
                record.append(record[n-1] + record[n-2])
            elif operations[i] == "D":
                record.append(2*record[n-1])
            else: 
                record.append(int(operations[i]))
            print(record)
        return sum(record)